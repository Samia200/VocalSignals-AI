# VocalSignals AI

A small Python project for generating and analyzing **synthetic, EMG-inspired signals**. The generated examples are artificial and are not medical measurements or a diagnostic tool.

## Setup

Use Python 3.10 or newer. From the project directory, create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

The program generates reproducible synthetic recordings, writes them to `data/raw/synthetic_emg.csv`, saves a plot to `results/plots/first_signals.png`, and prints extracted features and signal statistics. Running it replaces those generated output files.

## Security

Do not commit credentials, environment files, private keys, or real/personal biomedical recordings. See [SECURITY.md](SECURITY.md) for the dependency audit status and reporting guidance.

## License

No license has been selected. Public visibility on GitHub does not grant permission to reuse or redistribute this project; add a license only after the owner chooses one.