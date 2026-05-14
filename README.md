# AD User Lifecycle Automation

A Python-based mock tool that simulates Active Directory user lifecycle management — including automated account creation, disabling, and audit logging based on CSV input.

Built as a portfolio project to demonstrate IAM automation skills relevant to Identity & Access Management roles.

## Features

- CSV-driven user onboarding and offboarding
- Mock AD database (JSON) simulating real AD behavior
- Dry-run mode — preview actions without executing
- Dual-layer logging (console + timestamped log files)
- Idempotent execution — safe to run multiple times

## Project Structure
ad-lifecycle-automation/
├── main.py          # Entry point
├── csv_reader.py    # CSV parsing and User dataclass
├── mock_ad.py       # Mock Active Directory logic
├── logger.py        # Logging setup
├── data/
│   ├── users.csv        # Input: user actions
│   └── mock_ad_db.json  # Mock AD database
└── logs/            # Auto-generated log files
## Usage

```bash
# Preview mode (no changes made)
python3 main.py --dry-run

# Live mode
python3 main.py

# Custom CSV path
python3 main.py --csv path/to/your/file.csv
```

## CSV Format

```csv
first_name,last_name,email,department,action,title
John,Smith,john.smith@company.com,Engineering,create,Software Engineer
David,Chen,david.chen@company.com,HR,disable,HR Specialist
```

Supported actions: `create`, `disable`

## Skills Demonstrated

- Python (dataclasses, argparse, logging, json, csv)
- IAM concepts: user lifecycle, access provisioning, audit logging
- Idempotent design patterns
- Dry-run / safe execution patterns used in enterprise automation
