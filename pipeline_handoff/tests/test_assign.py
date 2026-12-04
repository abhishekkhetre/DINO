"""Tests for gaze-to-box assignment statuses."""

from __future__ import annotations

from gaze_objects.assign import assign_gaze_to_detections, point_in_box


def test_point_in_box_bounds():
    assert point_in_box(10, 10, 0, 0, 100, 100)
    assert not point_in_box(100, 10, 0, 0, 100, 100)  # exclusive max
    assert not point_in_box(-1, 10, 0, 0, 100, 100)


def _det(i, x0, y0, x1, y1, label="Tools", score=0.9):
    return {
        "detection_id": f"d{i}",
        "x_min": x0,
        "y_min": y0,
        "x_max": x1,
        "y_max": y1,
        "raw_label": label,
        "normalized_label": label,
        "score": score,
    }


def test_assigned_single_candidate():
    out = assign_gaze_to_detections(
        50,
        50,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[_det(0, 0, 0, 100, 100)],
    )
    assert out["assignment_status"] == "assigned"
    assert out["selected_detection_id"] == "d0"


def test_no_detected_target():
    out = assign_gaze_to_detections(
        50,
        50,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[_det(0, 80, 80, 100, 100)],
    )
    assert out["assignment_status"] == "no_detected_target"


def test_ambiguous_overlap():
    out = assign_gaze_to_detections(
        50,
        50,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[_det(0, 0, 0, 100, 100, "Manual"), _det(1, 40, 40, 60, 60, "Tools")],
    )
    assert out["assignment_status"] == "ambiguous"
    assert out["n_candidates"] == 2
    assert out["selected_detection_id"] is None


def test_same_normalized_label_not_ambiguous():
    out = assign_gaze_to_detections(
        50,
        50,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[
            {
                "detection_id": "d0",
                "x_min": 0,
                "y_min": 0,
                "x_max": 100,
                "y_max": 100,
                "raw_label": "grinder",
                "normalized_label": "Angle Grinder",
                "score": 0.4,
            },
            {
                "detection_id": "d1",
                "x_min": 20,
                "y_min": 20,
                "x_max": 80,
                "y_max": 80,
                "raw_label": "electric grinder",
                "normalized_label": "Angle Grinder",
                "score": 0.7,
            },
        ],
    )
    assert out["assignment_status"] == "assigned"
    assert out["selected_detection_id"] == "d1"
    assert out["selected_normalized_label"] == "Angle Grinder"
    assert out["assignment_reason"] == "same_normalized_label_highest_score"


def test_score_threshold_filters():
    out = assign_gaze_to_detections(
        50,
        50,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[_det(0, 0, 0, 100, 100, score=0.1)],
        score_threshold=0.3,
    )
    assert out["assignment_status"] == "no_detected_target"


def test_nested_tools_under_grinder_single_candidate():
    # Gaze only inside screwdriver; grinder does not contain gaze but does
    # contain the tool-box center → prefer Angle Grinder.
    out = assign_gaze_to_detections(
        55,
        55,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[
            {
                "detection_id": "ag",
                "x_min": 56,
                "y_min": 56,
                "x_max": 200,
                "y_max": 200,
                "raw_label": "angle grinder",
                "normalized_label": "Angle Grinder",
                "score": 0.5,
            },
            {
                "detection_id": "tool",
                "x_min": 50,
                "y_min": 50,
                "x_max": 70,
                "y_max": 70,
                "raw_label": "screwdriver",
                "normalized_label": "Tools",
                "score": 0.9,
            },
        ],
        prefer_nested_parent=True,
    )
    assert out["assignment_status"] == "assigned"
    assert out["selected_normalized_label"] == "Angle Grinder"
    assert out["selected_detection_id"] == "ag"
    assert out["assignment_reason"] == "nested_child_under_angle_grinder"


def test_nested_tools_overlap_prefers_grinder():
    out = assign_gaze_to_detections(
        55,
        55,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[
            _det(0, 0, 0, 200, 200, "Angle Grinder", score=0.4),
            _det(1, 40, 40, 80, 80, "Tools", score=0.9),
        ],
        prefer_nested_parent=True,
    )
    assert out["assignment_status"] == "assigned"
    assert out["selected_normalized_label"] == "Angle Grinder"
    assert out["assignment_reason"] == "prefer_angle_grinder_over_nested_child"


def test_manual_overlap_stays_ambiguous():
    # Manual must not be forced under Angle Grinder (Manual nesting regression).
    out = assign_gaze_to_detections(
        55,
        55,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[
            _det(0, 0, 0, 200, 200, "Angle Grinder", score=0.4),
            _det(1, 40, 40, 80, 80, "Manual", score=0.9),
        ],
        prefer_nested_parent=True,
    )
    assert out["assignment_status"] == "ambiguous"


def test_tools_near_expanded_grinder():
    # Gaze only in Tools; AG does not contain gaze or tool center, but gaze
    # falls in the expanded AG box.
    out = assign_gaze_to_detections(
        10,
        10,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[
            {
                "detection_id": "ag",
                "x_min": 40,
                "y_min": 40,
                "x_max": 100,
                "y_max": 100,
                "raw_label": "angle grinder",
                "normalized_label": "Angle Grinder",
                "score": 0.5,
            },
            {
                "detection_id": "tool",
                "x_min": 0,
                "y_min": 0,
                "x_max": 20,
                "y_max": 20,
                "raw_label": "tools",
                "normalized_label": "Tools",
                "score": 0.9,
            },
        ],
        prefer_nested_parent=True,
        nested_parent_expand_px=40,
    )
    assert out["assignment_status"] == "assigned"
    assert out["selected_normalized_label"] == "Angle Grinder"
    assert out["assignment_reason"] == "nested_child_under_angle_grinder"


def test_nested_parent_disabled_keeps_tools():
    out = assign_gaze_to_detections(
        55,
        55,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[
            _det(0, 0, 0, 200, 200, "Angle Grinder", score=0.4),
            _det(1, 50, 50, 70, 70, "Tools", score=0.9),
        ],
        prefer_nested_parent=False,
    )
    # Gaze only in Tools (AG also contains gaze here → ambiguous when disabled)
    assert out["assignment_status"] == "ambiguous"


def test_invalid_and_unmatched_and_unprocessed():
    assert (
        assign_gaze_to_detections(
            None,
            None,
            has_gaze_coordinates=False,
            in_frame=False,
            out_of_frame=False,
            association_status="matched",
            frame_processed=True,
            detections=[],
        )["assignment_status"]
        == "invalid_gaze"
    )
    assert (
        assign_gaze_to_detections(
            1,
            1,
            has_gaze_coordinates=True,
            in_frame=True,
            out_of_frame=False,
            association_status="unmatched_time",
            frame_processed=True,
            detections=[],
        )["assignment_status"]
        == "unmatched_time"
    )
    assert (
        assign_gaze_to_detections(
            1,
            1,
            has_gaze_coordinates=True,
            in_frame=True,
            out_of_frame=False,
            association_status="matched",
            frame_processed=False,
            detections=[],
        )["assignment_status"]
        == "frame_not_processed"
    )
    assert (
        assign_gaze_to_detections(
            -5,
            10,
            has_gaze_coordinates=True,
            in_frame=False,
            out_of_frame=True,
            association_status="matched",
            frame_processed=True,
            detections=[],
        )["assignment_status"]
        == "out_of_frame"
    )


def test_prefer_smallest_containing_picks_part_over_whole_tool():
    # Gaze inside both a large angle-grinder box and a small side-handle box.
    whole = _det(0, 0, 0, 200, 200, label="angle grinder", score=0.9)
    part = _det(1, 40, 40, 80, 90, label="side handle", score=0.5)
    out = assign_gaze_to_detections(
        50,
        50,
        has_gaze_coordinates=True,
        in_frame=True,
        out_of_frame=False,
        association_status="matched",
        frame_processed=True,
        detections=[whole, part],
        prefer_smallest_containing=True,
    )
    assert out["assignment_status"] == "assigned"
    assert out["selected_normalized_label"] == "side handle"
    assert out["assignment_reason"] == "prefer_smallest_containing"
