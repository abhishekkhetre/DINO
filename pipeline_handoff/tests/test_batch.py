"""Tests for batch recording discovery and config merge."""

from __future__ import annotations

from pathlib import Path

from gaze_objects.batch import (
    _write_batch_qc,
    build_recording_config,
    discover_recording_pairs,
    resolve_batch_recordings,
)


def test_discover_recording_pairs(tmp_path: Path):
    (tmp_path / "AA01_data_export.tsv").write_text("x\n", encoding="utf-8")
    (tmp_path / "AA01_scenevideo.mp4").write_bytes(b"0")
    (tmp_path / "BB02_data_export.tsv").write_text("x\n", encoding="utf-8")
    (tmp_path / "BB02 scenevideo.mp4").write_bytes(b"0")
    (tmp_path / "CC03_data_export.tsv").write_text("x\n", encoding="utf-8")  # no video
    (tmp_path / "XX_fehlerhaft_data_export.tsv").write_text("x\n", encoding="utf-8")
    (tmp_path / "XX_fehlerhaft_scenevideo.mp4").write_bytes(b"0")

    pairs = discover_recording_pairs(tmp_path)
    ids = [p["id"] for p in pairs]
    assert ids == ["AA01", "BB02"]


def test_discover_nested_tobii_data(tmp_path: Path):
    nested = tmp_path / "Participant_A" / "Recording1"
    nested.mkdir(parents=True)
    (nested / "SUBJ01_01_data_export.tsv").write_text("x\n", encoding="utf-8")
    (nested / "SUBJ01_01_scenevideo.mp4").write_bytes(b"0")
    other = tmp_path / "flat"
    other.mkdir()
    (other / "SUBJ02_01_data_export.tsv").write_text("x\n", encoding="utf-8")
    (other / "SUBJ02_01 scenevideo.mp4").write_bytes(b"0")

    pairs = discover_recording_pairs(tmp_path)
    ids = [p["id"] for p in pairs]
    assert ids == ["SUBJ01_01", "SUBJ02_01"]
    assert Path(pairs[0]["tsv_path"]).parent == nested.resolve()


def test_resolve_first_n_with_preferred(tmp_path: Path):
    (tmp_path / "SUBJ01_01_data_export.tsv").write_text("x\n", encoding="utf-8")
    (tmp_path / "SUBJ01_01_scenevideo.mp4").write_bytes(b"0")
    (tmp_path / "SUBJ02_01_data_export.tsv").write_text("x\n", encoding="utf-8")
    (tmp_path / "SUBJ02_01_scenevideo.mp4").write_bytes(b"0")
    (tmp_path / "ZZ99_data_export.tsv").write_text("x\n", encoding="utf-8")
    (tmp_path / "ZZ99_scenevideo.mp4").write_bytes(b"0")

    cfg = {
        "data_dir": str(tmp_path),
        "recordings": [
            {
                "id": "SUBJ01_01",
                "tsv": "SUBJ01_01_data_export.tsv",
                "video": "SUBJ01_01_scenevideo.mp4",
            }
        ],
        "select": {"mode": "first_n", "n": 2},
        "defaults": {"detector": {"backend": "sam3"}},
        "output_root": "outputs/tmp_batch",
    }
    recs = resolve_batch_recordings(cfg)
    assert len(recs) == 2
    assert recs[0]["id"] == "SUBJ01_01"
    assert recs[1]["id"] in {"SUBJ02_01", "ZZ99"}

    one = build_recording_config(cfg, recs[0])
    assert one["detector"]["backend"] == "sam3"
    assert one["output_dir"].endswith("SUBJ01_01")
    assert Path(one["tsv_path"]).name == "SUBJ01_01_data_export.tsv"


def test_preferred_missing_falls_back_to_discover(tmp_path: Path):
    nested = tmp_path / "sub"
    nested.mkdir()
    (nested / "SUBJ02_01_data_export.tsv").write_text("x\n", encoding="utf-8")
    (nested / "SUBJ02_01_scenevideo.mp4").write_bytes(b"0")
    (nested / "ZZ99_data_export.tsv").write_text("x\n", encoding="utf-8")
    (nested / "ZZ99_scenevideo.mp4").write_bytes(b"0")

    cfg = {
        "data_dir": str(tmp_path),
        "recordings": [
            {
                "id": "MISSING_01",
                "tsv": "MISSING_01_data_export.tsv",
                "video": "MISSING_01_scenevideo.mp4",
            }
        ],
        "select": {"mode": "first_n", "n": 2},
        "defaults": {},
        "output_root": "outputs/tmp_batch",
    }
    recs = resolve_batch_recordings(cfg)
    assert len(recs) == 2
    assert "MISSING_01" not in {r["id"] for r in recs}


def test_resolve_all_pairs(tmp_path: Path):
    for stem in ["SUBJ01_01", "SUBJ02_01", "SUBJ03_01"]:
        (tmp_path / f"{stem}_data_export.tsv").write_text("x\n", encoding="utf-8")
        (tmp_path / f"{stem}_scenevideo.mp4").write_bytes(b"0")

    cfg = {
        "data_dir": str(tmp_path),
        "recordings": [
            {
                "id": "SUBJ01_01",
                "tsv": "SUBJ01_01_data_export.tsv",
                "video": "SUBJ01_01_scenevideo.mp4",
            }
        ],
        "select": {"mode": "all"},
        "defaults": {},
        "output_root": "outputs/tmp_batch",
    }
    recs = resolve_batch_recordings(cfg)
    assert [r["id"] for r in recs] == ["SUBJ01_01", "SUBJ02_01", "SUBJ03_01"]


def test_qc_merge_updates_without_wiping(tmp_path: Path):
    out = tmp_path / "batch"
    out.mkdir()
    _write_batch_qc(
        out,
        [
            {"recording_id": "A", "status": "ok", "conditional_accuracy": 1.0},
            {"recording_id": "B", "status": "ok", "conditional_accuracy": 0.5},
        ],
        stages=["evaluate"],
        merge_existing=False,
    )
    summary = _write_batch_qc(
        out,
        [{"recording_id": "B", "status": "ok", "conditional_accuracy": 0.9}],
        stages=["evaluate"],
        merge_existing=True,
    )
    assert summary["n_recordings"] == 2
    by_id = {r["recording_id"]: r for r in summary["recordings"]}
    assert by_id["A"]["conditional_accuracy"] == 1.0
    assert by_id["B"]["conditional_accuracy"] == 0.9
