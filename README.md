# Validation practice: rides

Needs Python 3.12 or newer. Everything runs on your laptop.

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python validate_rides.py data/rides_2026-03-02.csv
python validate_rides.py data/rides_2026-03-03.csv
```

Results are written to `output/accepted.csv` and `output/quarantine.csv`. Complete `check_columns` and `problem_with`; do not change anything else.
