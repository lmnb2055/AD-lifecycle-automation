import json
import os
from datetime import datetime
from csv_reader import User

DB_FILE = "data/mock_ad_db.json"

def _load_db() -> dict:
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {"users": {}}

def _save_db(db: dict):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2, ensure_ascii=False)

def create_user(user: User, dry_run: bool = False) -> dict:
    db = _load_db()

    if user.username in db["users"]:
        return {"status": "skipped", "reason": f"The account {user.username} is exist"}

    account = {
        "username": user.username,
        "full_name": user.full_name,
        "email": user.email,
        "department": user.department,
        "title": user.title,
        "enabled": True,
        "created_at": datetime.now().isoformat(),
        "disabled_at": None
    }

    if not dry_run:
        db["users"][user.username] = account
        _save_db(db)
        return {"status": "created", "account": account}
    else:
        return {"status": "dry_run", "would_create": account}

def disable_user(user: User, dry_run: bool = False) -> dict:
    db = _load_db()

    if user.username not in db["users"]:
        return {"status": "skipped", "reason": f"The account {user.username} doesn't exist"}

    if not db["users"][user.username]["enabled"]:
        return {"status": "skipped", "reason": f"The account {user.username} is already stopped."}

    if not dry_run:
        db["users"][user.username]["enabled"] = False
        db["users"][user.username]["disabled_at"] = datetime.now().isoformat()
        _save_db(db)
        return {"status": "disabled", "username": user.username}
    else:
        return {"status": "dry_run", "would_disable": user.username}

def list_users() -> list:
    db = _load_db()
    return list(db["users"].values())


if __name__ == "__main__":
    from csv_reader import load_users
    users = load_users("data/users.csv")

    print("=== DRY RUN mode status ===\n")
    for u in users:
        if u.action == "create":
            result = create_user(u, dry_run=True)
        elif u.action == "disable":
            result = disable_user(u, dry_run=True)
        print(f"  {u.username}: {result}")

    print("\n=== run status ===\n")
    for u in users:
        if u.action == "create":
            result = create_user(u, dry_run=False)
        elif u.action == "disable":
            result = disable_user(u, dry_run=False)
        print(f"  {u.username}: {result['status']}")

    print("\n=== Current AD database status ===\n")
    for account in list_users():
        status = "✓ activate" if account["enabled"] else "✗ stopped"
        print(f"  [{status}] {account['full_name']} | {account['username']} | {account['department']}")
