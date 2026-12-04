"""Gaze-to-detection assignment with explicit uncertainty statuses."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable

import pandas as pd

from gaze_objects.detectors.label_map import normalize_label
from gaze_objects.masks import (
    attach_masks_to_detections,
    load_detection_masks,
    point_in_mask,
)
from gaze_objects.part_geometry import DEFAULT_PART_OBJECTS, classify_gaze_part


ASSIGNMENT_STATUSES = (
    "assigned",
    "no_detected_target",
    "ambiguous",
    "invalid_gaze",
    "out_of_frame",
    "unmatched_time",
    "frame_not_processed",
)

# When gaze lands on a Tools box that sits inside / near an Angle Grinder box,
# prefer the grinder (Tobii AG AOIs are often broad work regions).
# Do NOT nest Manual under AG — that destroyed cases where Manual is a real AOI.
NESTED_CHILD_TO_PARENT = {
    "Tools": "Angle Grinder",
}


def point_in_box(x: float, y: float, x_min: float, y_min: float, x_max: float, y_max: float) -> bool:
    """Inclusive min, exclusive max — consistent with in-frame gaze policy."""
    return (x >= x_min) and (x < x_max) and (y >= y_min) and (y < y_max)


def gaze_hits_detection(
    x: float,
    y: float,
    det: dict[str, Any],
    *,
    hit_test: str = "box",
) -> bool:
    """
    Test whether gaze hits a detection.

    ``hit_test``:
      - ``box``: axis-aligned box (default / legacy)
      - ``mask``: binary silhouette when present, else fall back to box
    """
    mode = str(hit_test or "box").strip().lower()
    if mode == "mask":
        mask = det.get("mask")
        if mask is not None:
            return point_in_mask(x, y, mask)
        # Fallback keeps pipeline usable if masks were not saved.
        return point_in_box(
            x,
            y,
            float(det["x_min"]),
            float(det["y_min"]),
            float(det["x_max"]),
            float(det["y_max"]),
        )
    return point_in_box(
        x,
        y,
        float(det["x_min"]),
        float(det["y_min"]),
        float(det["x_max"]),
        float(det["y_max"]),
    )


def _norm_label(det: dict[str, Any]) -> str | None:
    lab = det.get("normalized_label")
    if lab is None or (isinstance(lab, float) and pd.isna(lab)):
        return None
    text = str(lab).strip()
    return text or None


def _det_area(det: dict[str, Any]) -> float:
    return max(0.0, float(det["x_max"]) - float(det["x_min"])) * max(
        0.0, float(det["y_max"]) - float(det["y_min"])
    )


def _box_center_in(inner: dict[str, Any], outer: dict[str, Any]) -> bool:
    cx = (float(inner["x_min"]) + float(inner["x_max"])) / 2.0
    cy = (float(inner["y_min"]) + float(inner["y_max"])) / 2.0
    return point_in_box(
        cx,
        cy,
        float(outer["x_min"]),
        float(outer["y_min"]),
        float(outer["x_max"]),
        float(outer["y_max"]),
    )


def _boxes_overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
    x0 = max(float(a["x_min"]), float(b["x_min"]))
    y0 = max(float(a["y_min"]), float(b["y_min"]))
    x1 = min(float(a["x_max"]), float(b["x_max"]))
    y1 = min(float(a["y_max"]), float(b["y_max"]))
    return (x1 > x0) and (y1 > y0)


def _point_in_expanded_box(
    x: float,
    y: float,
    det: dict[str, Any],
    expand_px: float,
) -> bool:
    pad = max(0.0, float(expand_px))
    return point_in_box(
        x,
        y,
        float(det["x_min"]) - pad,
        float(det["y_min"]) - pad,
        float(det["x_max"]) + pad,
        float(det["y_max"]) + pad,
    )


def _passes_det_filters(
    det: dict[str, Any],
    *,
    score_threshold: float,
    require_normalized_label: bool,
) -> bool:
    if float(det.get("score", 0.0)) < score_threshold:
        return False
    if require_normalized_label and not _norm_label(det):
        return False
    return True


def _parent_dets(
    parent_lab: str,
    detections: Iterable[dict[str, Any]],
    *,
    score_threshold: float,
    require_normalized_label: bool,
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for det in detections:
        if not _passes_det_filters(
            det,
            score_threshold=score_threshold,
            require_normalized_label=require_normalized_label,
        ):
            continue
        if _norm_label(det) == parent_lab:
            out.append(det)
    return out


def _find_nested_parent(
    child: dict[str, Any],
    detections: Iterable[dict[str, Any]],
    *,
    gaze_x: float,
    gaze_y: float,
    score_threshold: float,
    require_normalized_label: bool,
    expand_px: float,
) -> dict[str, Any] | None:
    parent_lab = NESTED_CHILD_TO_PARENT.get(_norm_label(child) or "")
    if not parent_lab:
        return None
    parents = _parent_dets(
        parent_lab,
        detections,
        score_threshold=score_threshold,
        require_normalized_label=require_normalized_label,
    )
    if not parents:
        return None

    # Prefer geometric nesting, then overlap, then gaze near expanded parent.
    nested = [p for p in parents if _box_center_in(child, p)]
    if nested:
        return max(nested, key=lambda d: float(d.get("score", 0.0)))

    overlapping = [p for p in parents if _boxes_overlap(child, p)]
    if overlapping:
        return max(overlapping, key=lambda d: float(d.get("score", 0.0)))

    near = [p for p in parents if _point_in_expanded_box(gaze_x, gaze_y, p, expand_px)]
    if near:
        return max(near, key=lambda d: float(d.get("score", 0.0)))
    return None


def _fill_assigned(base: dict[str, Any], chosen: dict[str, Any], reason: str) -> dict[str, Any]:
    base["selected_detection_id"] = str(chosen["detection_id"])
    base["selected_raw_label"] = chosen.get("raw_label")
    base["selected_normalized_label"] = chosen.get("normalized_label")
    base["selected_score"] = float(chosen.get("score", 0.0))
    base["assignment_status"] = "assigned"
    base["assignment_reason"] = reason
    return base


def assign_gaze_to_detections(
    gaze_x: float | None,
    gaze_y: float | None,
    *,
    has_gaze_coordinates: bool,
    in_frame: bool,
    out_of_frame: bool,
    association_status: str,
    frame_processed: bool,
    detections: Iterable[dict[str, Any]],
    score_threshold: float = 0.3,
    require_normalized_label: bool = False,
    prefer_nested_parent: bool = False,
    nested_parent_expand_px: float = 80.0,
    prefer_smallest_containing: bool = False,
    hit_test: str = "box",
) -> dict[str, Any]:
    """
    Baseline assignment for one gaze sample.

    Candidates must pass score_threshold (and optional label requirement) and
    contain the gaze under ``hit_test`` (``box`` or ``mask``).
    Exactly one containing candidate -> assigned.
    None -> no_detected_target (only if frame was processed and gaze eligible).
    Several -> ambiguous, unless:
      - ``prefer_nested_parent`` resolves Tools under / near Angle Grinder, or
      - ``prefer_smallest_containing`` picks the smallest box (parts over whole tool).
    """
    base = {
        "selected_detection_id": None,
        "selected_raw_label": None,
        "selected_normalized_label": None,
        "selected_score": None,
        "candidate_detection_ids": [],
        "n_candidates": 0,
        "assignment_status": None,
        "assignment_reason": None,
        "hit_test": str(hit_test or "box"),
    }

    if association_status != "matched":
        base["assignment_status"] = "unmatched_time"
        base["assignment_reason"] = "gaze_not_matched_to_frame"
        return base

    if not has_gaze_coordinates:
        base["assignment_status"] = "invalid_gaze"
        base["assignment_reason"] = "missing_gaze_coordinates"
        return base

    if out_of_frame or not in_frame:
        base["assignment_status"] = "out_of_frame"
        base["assignment_reason"] = "gaze_outside_scene_bounds"
        return base

    if not frame_processed:
        base["assignment_status"] = "frame_not_processed"
        base["assignment_reason"] = "no_detections_cached_for_frame"
        return base

    if gaze_x is None or gaze_y is None or pd.isna(gaze_x) or pd.isna(gaze_y):
        base["assignment_status"] = "invalid_gaze"
        base["assignment_reason"] = "gaze_xy_nan"
        return base

    dets = list(detections)
    gx, gy = float(gaze_x), float(gaze_y)
    candidates: list[dict[str, Any]] = []
    for det in dets:
        if not _passes_det_filters(
            det,
            score_threshold=score_threshold,
            require_normalized_label=require_normalized_label,
        ):
            continue
        if gaze_hits_detection(gx, gy, det, hit_test=hit_test):
            candidates.append(det)

    ids = [str(d["detection_id"]) for d in candidates]
    base["candidate_detection_ids"] = ids
    base["n_candidates"] = len(candidates)
    hit_mode = str(hit_test or "box").strip().lower()

    if len(candidates) == 0:
        base["assignment_status"] = "no_detected_target"
        base["assignment_reason"] = (
            "no_mask_contains_gaze" if hit_mode == "mask" else "no_box_contains_gaze"
        )
        return base

    if len(candidates) > 1:
        # If every containing box maps to the same study AOI (e.g. grinder /
        # electric grinder synonyms), treat as a single assignment — pick
        # highest score. Different AOIs still count as ambiguous.
        norm_labels = [_norm_label(d) for d in candidates]
        unique_norms = {n for n in norm_labels if n is not None}
        if len(unique_norms) == 1 and None not in norm_labels:
            chosen = max(candidates, key=lambda d: float(d.get("score", 0.0)))
            return _fill_assigned(base, chosen, "same_normalized_label_highest_score")

        # Gaze in Angle Grinder + nested child (Tools/Manual) → prefer AG.
        if prefer_nested_parent and "Angle Grinder" in unique_norms:
            others = unique_norms - {"Angle Grinder"}
            if others and others.issubset(set(NESTED_CHILD_TO_PARENT)):
                grinders = [c for c in candidates if _norm_label(c) == "Angle Grinder"]
                chosen = max(grinders, key=lambda d: float(d.get("score", 0.0)))
                return _fill_assigned(base, chosen, "prefer_angle_grinder_over_nested_child")

        # Parts / nested fine labels: prefer the smallest containing detection.
        if prefer_smallest_containing:
            chosen = min(
                candidates,
                key=lambda d: (_det_area(d), -float(d.get("score", 0.0))),
            )
            return _fill_assigned(base, chosen, "prefer_smallest_containing")

        base["assignment_status"] = "ambiguous"
        base["assignment_reason"] = (
            "multiple_masks_contain_gaze" if hit_mode == "mask" else "multiple_boxes_contain_gaze"
        )
        return base

    chosen = candidates[0]
    if prefer_nested_parent:
        parent = _find_nested_parent(
            chosen,
            dets,
            gaze_x=gx,
            gaze_y=gy,
            score_threshold=score_threshold,
            require_normalized_label=require_normalized_label,
            expand_px=nested_parent_expand_px,
        )
        if parent is not None:
            return _fill_assigned(base, parent, "nested_child_under_angle_grinder")
    reason = "single_containing_mask" if hit_mode == "mask" else "single_containing_box"
    return _fill_assigned(base, chosen, reason)


def assign_table(
    gaze_frame_df: pd.DataFrame,
    detections_df: pd.DataFrame,
    *,
    score_threshold: float = 0.3,
    require_normalized_label: bool = False,
    prefer_nested_parent: bool = False,
    nested_parent_expand_px: float = 80.0,
    prefer_smallest_containing: bool = False,
    label_map_mode: str = "study_aoi",
    frame_id_col: str = "frame_index",
    hit_test: str = "box",
    masks_dir: str | Path | None = None,
    part_geometry: bool = False,
    part_objects: list[str] | None = None,
) -> pd.DataFrame:
    """
    Assign each gaze row using detections grouped by frame_index.

    ``gaze_frame_df`` should already include association + eligibility columns.
    When ``hit_test='mask'``, load ``detection_masks.npz`` from ``masks_dir``
    (defaults to same folder as detections if paths are relative via caller).
    """
    masks_by_id: dict[str, Any] = {}
    if str(hit_test or "box").strip().lower() == "mask" and masks_dir is not None:
        masks_by_id = load_detection_masks(masks_dir)

    processed_frames = set()
    by_frame: dict[int, list[dict[str, Any]]] = {}
    if len(detections_df):
        for _, row in detections_df.iterrows():
            fi = int(row[frame_id_col])
            processed_frames.add(fi)
            det = row.to_dict()
            # Re-apply current phrase→label map so map fixes work without re-detect.
            raw = det.get("raw_label")
            if raw is not None and str(raw).strip():
                det["normalized_label"] = normalize_label(str(raw), mode=label_map_mode)
            by_frame.setdefault(fi, []).append(det)

    if masks_by_id:
        for fi, dets in list(by_frame.items()):
            by_frame[fi] = attach_masks_to_detections(dets, masks_by_id)

    records = []
    for _, g in gaze_frame_df.iterrows():
        fi = int(g[frame_id_col]) if pd.notna(g.get(frame_id_col)) and int(g.get(frame_id_col, -1)) >= 0 else -1
        result = assign_gaze_to_detections(
            g.get("gaze_x_px"),
            g.get("gaze_y_px"),
            has_gaze_coordinates=bool(g.get("has_gaze_coordinates", False)),
            in_frame=bool(g.get("in_frame", False)),
            out_of_frame=bool(g.get("out_of_frame", False)),
            association_status=str(g.get("association_status", "unmatched_time")),
            frame_processed=fi in processed_frames,
            detections=by_frame.get(fi, []),
            score_threshold=score_threshold,
            require_normalized_label=require_normalized_label,
            prefer_nested_parent=prefer_nested_parent,
            nested_parent_expand_px=nested_parent_expand_px,
            prefer_smallest_containing=prefer_smallest_containing,
            hit_test=hit_test,
        )
        part_fields = {
            "part_label": None,
            "part_zone": None,
            "part_axis_t": None,
            "attended_part_label": None,
        }
        if (
            part_geometry
            and result.get("assignment_status") == "assigned"
            and result.get("selected_detection_id") is not None
        ):
            # Find chosen det (with mask) on this frame.
            chosen_id = str(result["selected_detection_id"])
            chosen = next(
                (
                    d
                    for d in by_frame.get(fi, [])
                    if str(d.get("detection_id")) == chosen_id
                ),
                None,
            )
            if chosen is not None:
                gx, gy = g.get("gaze_x_px"), g.get("gaze_y_px")
                if gx is not None and gy is not None and pd.notna(gx) and pd.notna(gy):
                    allow = (
                        {str(x).strip().lower() for x in part_objects}
                        if part_objects
                        else DEFAULT_PART_OBJECTS
                    )
                    part_fields = classify_gaze_part(
                        float(gx),
                        float(gy),
                        chosen.get("mask"),
                        result.get("selected_normalized_label"),
                        part_objects=allow,
                    )
        records.append(
            {
                "source_row_id": g.get("source_row_id"),
                "frame_index": fi,
                "recording_time_s": g.get("recording_time_s_provisional", g.get("recording_time_s")),
                "video_time_s": g.get("video_time_s"),
                "temporal_residual_s": g.get("temporal_residual_s"),
                "gaze_x_px": g.get("gaze_x_px"),
                "gaze_y_px": g.get("gaze_y_px"),
                **result,
                **part_fields,
                "candidate_detection_ids": "|".join(result["candidate_detection_ids"]),
            }
        )
    return pd.DataFrame.from_records(records)
