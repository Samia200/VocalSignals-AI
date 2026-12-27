
from pathlib import Path

import matplotlib.pyplot as plt

from src.signal_generator import generate_dataset
from src.feature_extraction import extract_features
from src.signal_analysis import calculate_signal_statistics


PROJECT_ROOT = Path(__file__).resolve().parent


def main():

    print("================================")
    print("       VOCALSIGNAL AI")
    print("================================")

    # 1. Generate dataset
    dataset = generate_dataset(
        recordings_per_class=5,
        sampling_frequency=1000,
        duration=2
    )

    # 2. Save dataset
    dataset_path = PROJECT_ROOT / "data" / "raw" / "synthetic_emg.csv"
    dataset_path.parent.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(dataset_path, index=False)

    print("\nDataset generated successfully!")
    print("Dataset shape:", dataset.shape)

    print("\nActivity distribution:")
    print(dataset.groupby("activity")["recording_id"].nunique())

    # 3. Visualize signals
    plt.figure(figsize=(12, 7))

    activities = ["Rest", "Moderate", "Strong"]

    for index, activity in enumerate(activities, 1):

        recording = dataset[
            dataset["recording_id"] == f"{activity}_001"
        ]

        plt.subplot(3, 1, index)

        plt.plot(recording["time_s"], recording["signal"])

        plt.title(f"{activity} Activity")
        plt.xlabel("Time (seconds)")
        plt.ylabel("Amplitude")
        plt.grid(True)

    plt.tight_layout()
    plot_path = PROJECT_ROOT / "results" / "plots" / "first_signals.png"
    plot_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(plot_path, dpi=150)
    plt.show()

    # 4. Extract features
    print("\nFEATURE EXTRACTION RESULTS")

    for activity in activities:

        recording = dataset[
            dataset["recording_id"] == f"{activity}_001"
        ]

        signal = recording["signal"].to_numpy()

        features = extract_features(signal)

        print(f"\n{activity}:")

        for feature, value in features.items():
            print(f"{feature}: {value:.6f}")

    print("\nSIGNAL ANALYSIS")
    for activity in activities:
        recording = dataset[dataset["recording_id"] == f"{activity}_001"]
        statistics = calculate_signal_statistics(recording["signal"].to_numpy())
        print(f"\n{activity}:")
        for measurement, value in statistics.items():
            print(f"{measurement}: {value:.4f}")

    print("\nVocalSignal AI completed successfully!")


if __name__ == "__main__":
    main()
