import csv
import random
from pathlib import Path
from datetime import datetime, timedelta

random.seed(42)                      # same data every run
Path("data").mkdir(exist_ok=True)    # folder for the CSV files

cities = ["Amman", "amman ", "عمان", "Irbid", "irbid", "Zarqa", "Zarka","اربد" ,"الزرقاء"]

users = []
for user_id in range(1, 501):        # 500 users
    users.append([user_id, random.choice(cities)])

with open("data/users.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["user_id", "city"])
    writer.writerows(users)

print("users created:", len(users))

# category: (lowest price, highest price)
categories = {
    "Cars": (3000, 30000),
    "Mobiles": (40, 900),
    "Furniture": (20, 600),
    "Electronics": (15, 800),
}
start = datetime(2026, 9, 1)

listings = []
for listing_id in range(1, 2001):
    category = random.choice(list(categories))
    low, high = categories[category]
    price = random.randint(low, high)

    if random.random() < 0.08:       # about 8% get a bad price
        price = random.choice(["", 0, -price])

    posted_at = start + timedelta(minutes=random.randint(0, 129600))  # 90 days

    listings.append([listing_id, random.randint(1, 500), category,
                     random.choice(cities), price, posted_at.isoformat()])

listings += random.sample(listings, 30)   # 30 duplicates

with open("data/listings.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["listing_id", "seller_id", "category", "city", "price", "posted_at"])
    writer.writerows(listings)

print("listings created:", len(listings))

def make_events(count):
    events = []
    for event_id in range(1, count + 1):
        listing_id = random.randint(1, 1800)     # look at this number
        posted_at = datetime.fromisoformat(listings[listing_id - 1][5])
        event_time = posted_at + timedelta(minutes=random.randint(1, 20160))  # within 14 days
        events.append([event_id, listing_id, random.randint(1, 500),
                       event_time.isoformat()])
    return events


def save(name, header, rows):
    with open(f"data/{name}.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(name, "created:", len(rows))


views = make_events(12000)
messages = make_events(2500)

# 20 messages about a listing that doesn't exist
for n in range(1, 21):
    messages.append([2500 + n, 99999, 1, start.isoformat()])

save("views", ["view_id", "listing_id", "user_id", "viewed_at"], views)
save("messages", ["message_id", "listing_id", "user_id", "sent_at"], messages)