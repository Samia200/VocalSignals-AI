import math
import numbers

import numpy as np
import pandas as pd

from scipy.signal import butter, sosfiltfilt

#signals settings
ACTIVITY_LEVELS = {
    'Rest': 0.03,#each class has a different  amplitude scale
    'Moderate': 0.25,
    'Strong': 0.55
}
MAX_SAMPLES_PER_SIGNAL = 1_000_000
MAX_DATASET_SAMPLES = 2_000_000

#generate one synthetic EMG-inspired signal
def generate_signal(
    activity,
    sampling_frequency=1000,
    duration=2,
    rng=None
):
    if activity not in ACTIVITY_LEVELS:
        raise ValueError("activity must be one of the supported activity levels")
    if isinstance(sampling_frequency, bool) or not isinstance(sampling_frequency, numbers.Integral):
        raise ValueError("sampling_frequency must be an integer")
    if sampling_frequency <= 900:
        raise ValueError("sampling_frequency must exceed 900 Hz")
    if isinstance(duration, bool) or not isinstance(duration, numbers.Real):
        raise ValueError("duration must be a finite positive number")
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("duration must be a finite positive number")
    if rng is None:
        rng = np.random.default_rng()

    # number of samples
    number_of_samples = int(sampling_frequency * duration)
    if number_of_samples < 1:
        raise ValueError("duration and sampling_frequency must produce at least one sample")
    if number_of_samples > MAX_SAMPLES_PER_SIGNAL:
        raise ValueError("requested signal exceeds the maximum supported sample count")

    # time axis
    time = np.arange(number_of_samples) / sampling_frequency

    # generate random electrical activity
    raw_signal = rng.normal(0, 1, number_of_samples)

    # apply band-pass filter
    filter_coefficients = butter(
        4,
        [20, 450],
        btype='bandpass',
        fs=sampling_frequency,
        output='sos'
    )

    filtered_signal = sosfiltfilt(filter_coefficients, raw_signal)

    # normalized the random signals
    rms = np.sqrt(np.mean(filtered_signal**2))
    normalized_signal = filtered_signal / (rms + 1e-12)

    # create a slowly varying amplitude envelope
    phase = rng.uniform(0, 2 * np.pi)
    envelope = 0.75 + 0.25 * np.cos(2 * np.pi * 1.2 * time + phase)

    amplitude = ACTIVITY_LEVELS[activity]
    signal = amplitude * envelope * normalized_signal

    # Add small bg noise
    background_noise = rng.normal(0, 0.005, number_of_samples)
    signal = signal + background_noise

    return time, signal


# 3. Generate a complete labeled dataset
def generate_dataset(
    recordings_per_class=5,
    sampling_frequency=1000,
    duration=2,
    seed=42
):
    if (
        isinstance(recordings_per_class, bool)
        or not isinstance(recordings_per_class, numbers.Integral)
        or recordings_per_class < 1
    ):
        raise ValueError("recordings_per_class must be a positive integer")
    if isinstance(sampling_frequency, bool) or not isinstance(sampling_frequency, numbers.Integral):
        raise ValueError("sampling_frequency must be an integer")
    if sampling_frequency <= 900:
        raise ValueError("sampling_frequency must exceed 900 Hz")
    if isinstance(duration, bool) or not isinstance(duration, numbers.Real):
        raise ValueError("duration must be a finite positive number")
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("duration must be a finite positive number")
    samples_per_recording = int(sampling_frequency * duration)
    if samples_per_recording < 1:
        raise ValueError("duration and sampling_frequency must produce at least one sample")
    if samples_per_recording * recordings_per_class * len(ACTIVITY_LEVELS) > MAX_DATASET_SAMPLES:
        raise ValueError("requested dataset exceeds the maximum supported sample count")

    rng = np.random.default_rng(seed)

    recordings = []

    for activity in ACTIVITY_LEVELS:
        for recording_number in range(1, recordings_per_class + 1):
            time, signal = generate_signal(
                activity=activity,
                sampling_frequency=sampling_frequency,
                duration=duration,
                rng=rng
            )

            recording_id = f"{activity}_{recording_number:03d}"

            recording = pd.DataFrame({
                "recording_id": recording_id,
                "time_s": time,
                "signal": signal,
                "activity": activity
            })

            recordings.append(recording)

    # Combine all recordings
    dataset = pd.concat(recordings, ignore_index=True)

    return dataset

