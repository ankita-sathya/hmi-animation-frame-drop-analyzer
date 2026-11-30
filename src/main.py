import json

def calculate_frame_delta(timestamps: list) -> list:
    """Calculate frame deltas from timestamps."""
    return [round(timestamps[i] - timestamps[i-1], 3) for i in range(1, len(timestamps))]

def detect_ui_stutter(deltas: list, threshold: float = 0.05) -> list:
    """Detect UI stutter based on frame delta threshold."""
    return [delta > threshold for delta in deltas]

def analyze_frame_drop(framedrops: list) -> dict:
    """Analyze frame drops and count occurrences."""
    return {drop: framedrops.count(drop) for drop in set(framedrops)}

def demo() -> dict:
    """Run analysis on sample data."""
    timestamps = [0.0, 0.016, 0.032, 0.048, 0.064, 0.1, 0.116, 0.132, 0.148, 0.164, 0.18, 0.196, 0.212, 0.228, 0.244, 0.26]
    deltas = calculate_frame_delta(timestamps)
    stutter = detect_ui_stutter(deltas)
    framedrops = [1 if s else 0 for s in stutter]
    analysis = analyze_frame_drop(framedrops)
    return {
        "deltas": deltas,
        "stutter": stutter,
        "framedrops": framedrops,
        "analysis": analysis
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
