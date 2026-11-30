from src.main import calculate_frame_delta, detect_ui_stutter, analyze_frame_drop, demo

def test_calculate_frame_delta():
    timestamps = [0.0, 0.016, 0.032, 0.048, 0.064, 0.1, 0.116, 0.132, 0.148, 0.164, 0.18, 0.196, 0.212, 0.228, 0.244, 0.26]
    expected_deltas = [0.016, 0.016, 0.016, 0.016, 0.036, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016]
    assert calculate_frame_delta(timestamps) == expected_deltas

def test_detect_ui_stutter():
    deltas = [0.016, 0.016, 0.016, 0.016, 0.036, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016]
    expected_stutter = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    assert detect_ui_stutter(deltas) == expected_stutter

def test_analyze_frame_drop():
    framedrops = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    expected_analysis = {0: 15}
    assert analyze_frame_drop(framedrops) == expected_analysis

def test_demo():
    result = demo()
    expected_deltas = [0.016, 0.016, 0.016, 0.016, 0.036, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016, 0.016]
    expected_stutter = [False, False, False, False, False, False, False, False, False, False, False, False, False, False, False]
    expected_framedrops = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    expected_analysis = {0: 15}
    assert result["deltas"] == expected_deltas
    assert result["stutter"] == expected_stutter
    assert result["framedrops"] == expected_framedrops
    assert result["analysis"] == expected_analysis
