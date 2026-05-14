import argparse
from csv_reader import load_users
from mock_ad import create_user, disable_user, list_users
from logger import setup_logger

def process_users(csv_path: str, dry_run: bool = False):
    logger = setup_logger()
    mode = "DRY RUN" if dry_run else "LIVE"
    logger.info(f"=== AD User Lifecycle Automation start [{mode} mode] ===")

    users = load_users(csv_path)
    logger.info(f"Read {len(users)} user data")

    results = {"created": 0, "disabled": 0, "skipped": 0, "error": 0}

    for user in users:
        try:
            if user.action == "create":
                result = create_user(user, dry_run=dry_run)
            elif user.action == "disable":
                result = disable_user(user, dry_run=dry_run)
            else:
                logger.warning(f"Unknown action: {user.action} — skip {user.username}")
                results["skipped"] += 1
                continue

            status = result["status"]
            results[status if status in results else "error"] += 1

            if status == "created":
                logger.info(f"✓ Creat account: {user.username} | {user.department} | {user.title}")
            elif status == "disabled":
                logger.info(f"✓ Stop account: {user.username}")
            elif status == "skipped":
                logger.warning(f"⚠ Skip account: {user.username} — {result.get('reason', '')}")
            elif status == "dry_run":
                action_desc = "Creat" if user.action == "create" else "stop"
                logger.info(f"[DRY RUN] Expected {action_desc}: {user.username}")

        except Exception as e:
            logger.error(f"✗ Handle {user.username} Error: {e}")
            results["error"] += 1

    logger.info("=== Implement Summary ===")
    logger.info(f"Create: {results['created']} | Stop: {results['disabled']} | Skip: {results['skipped']} | Error: {results['error']}")

    if not dry_run:
        print("\n Current AD status：")
        for account in list_users():
            status = "✓ Activated" if account["enabled"] else "✗ disabled"
            print(f"  [{status}] {account['full_name']} | {account['username']} | {account['department']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AD User Lifecycle Automation")
    parser.add_argument("--csv", default="data/users.csv", help="CSV filepath")
    parser.add_argument("--dry-run", action="store_true", help="View mode")
    args = parser.parse_args()

    process_users(csv_path=args.csv, dry_run=args.dry_run)
