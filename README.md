# Validation practice: rides

Needs Python 3.12 (the course pins 3.12; see `.python-version`). Everything runs on your laptop.

```bash
python3.12 -m venv .venv          # Windows: py -3.12 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python validate_rides.py data/rides_2026-03-02.csv
python validate_rides.py data/rides_2026-03-03.csv
```

Results are written to `output/accepted.csv` and `output/quarantine.csv`. Complete `check_columns` and `problem_with`; do not change anything else.

Empty files, header-only files, and CSV parse errors are rejected before output files are written. Rejection preserves any existing output from an earlier run. Counts are reconciled before writing accepted and quarantine files.
Treat `(0, 0)` as out of area for the rides fixture, not as an invalid coordinate everywhere.
