import csv
from dataclasses import dataclass

@dataclass
class User:
    first_name: str
    last_name: str
    email: str
    department: str
    action: str
    title: str

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def username(self):
        return f"{self.first_name.lower()}.{self.last_name.lower()}"


def load_users(filepath: str) -> list[User]:
    users = []
    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            user = User(
                first_name=row['first_name'].strip(),
                last_name=row['last_name'].strip(),
                email=row['email'].strip(),
                department=row['department'].strip(),
                action=row['action'].strip().lower(),
                title=row['title'].strip()
            )
            users.append(user)
    return users


if __name__ == "__main__":
    users = load_users("data/users.csv")
    print(f"載入 {len(users)} 筆使用者資料：\n")
    for u in users:
        print(f"  [{u.action.upper()}] {u.full_name} | {u.username} | {u.department} | {u.title}")
