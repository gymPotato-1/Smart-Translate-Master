# This module will estimate the fundamental frequency of the 
# input speech and classify its voice type (female/male)
# frequency in Hz: male: 70-155; uncertain: 155-180; female: 180-350
import numpy as np


SAMPLE_RATE = 16000


def detect_pitch(frame, sample_rate=SAMPLE_RATE):
    frame = np.asarray(frame, dtype=np.float64)
    frame = frame - np.mean(frame)

    # Ignore silence and very quiet audio.
    if np.sqrt(np.mean(frame ** 2)) < 150:
        return None

    frame = frame * np.hanning(len(frame))

    correlation = np.correlate(
        frame, frame, mode="full"
    )[len(frame) - 1:]

    min_lag = int(sample_rate / 350)
    max_lag = int(sample_rate / 70)

    if correlation[0] <= 0:
        return None

    peaks = [
        lag for lag in range(min_lag, max_lag)
        if correlation[lag] > correlation[lag - 1]
        and correlation[lag] > correlation[lag + 1]
    ]

    if not peaks:
        return None

    best_lag = max(peaks, key=lambda lag: correlation[lag])

    confidence = correlation[best_lag] / correlation[0]

    if confidence < 0.45:
        return None

    return sample_rate / best_lag


def classify_voice(audio_bytes):
    samples = np.frombuffer(audio_bytes, dtype="<i2")

    frame_size = 1024
    hop_size = 512

    pitches = []

    for start in range(
        0, len(samples) - frame_size + 1, hop_size
    ):
        frame = samples[start:start + frame_size]

        pitch = detect_pitch(frame)

        if pitch is not None:
            pitches.append(pitch)

    if len(pitches) < 5:
        return "unknown"

    median_pitch = float(np.median(pitches))

    print(f"Detected pitch: {median_pitch:.1f} Hz")

    if median_pitch < 155:
        return "male"

    if median_pitch > 180:
        return "female"

    return "unknown"
