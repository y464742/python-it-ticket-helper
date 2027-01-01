"""IT Ticket Helper - a small Python practice project by Yasir Ali.

It helps classify simple IT support tickets by keyword and priority.
Run: python main.py
"""

TICKETS = [
    {"user": "Sara", "issue": "Cannot login, password expired"},
    {"user": "Omar", "issue": "Printer not working on floor 2"},
    {"user": "Lina", "issue": "Internet is very slow"},
    {"user": "Khalid", "issue": "Laptop screen is black, urgent"},
]

RULES = [
    (["password", "login"], "Account", "Medium"),
    (["printer"], "Hardware", "Low"),
    (["internet", "network", "slow"], "Network", "Medium"),
    (["black", "urgent", "down"], "Hardware", "High"),
]


def classify(issue: str) -> tuple[str, str]:
    text = issue.lower()
    for keywords, category, priority in RULES:
        if any(word in text for word in keywords):
            return category, priority
    return "General", "Low"


def main() -> None:
    print("IT Support Tickets")
    print("-" * 40)
    for i, ticket in enumerate(TICKETS, start=1):
        category, priority = classify(ticket["issue"])
        print(f"{i}. {ticket['user']}: {ticket['issue']}")
        print(f"   Category: {category} | Priority: {priority}")


if __name__ == "__main__":
    main()
