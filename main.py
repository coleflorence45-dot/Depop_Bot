# main.py
import time
import random
from config import SEARCH_KEYWORDS, CHECK_INTERVAL_SECONDS
from depop import fetch_listings, format_item, get_session_cookie, passes_filters
from telegram_bot import send_alert
from tracker import load_seen, save_seen, is_new
from bot_controls import start_bot_thread
from image_check import check_image

get_session_cookie()
start_bot_thread()

def seed_seen_items():
    print("⏳ Seeding existing Depop listings, no alerts will be sent...")
    seen_ids = load_seen()
    new_seen = set(seen_ids)
    for keyword in SEARCH_KEYWORDS:
        items = fetch_listings(keyword)
        for raw_item in items:
            new_seen.add(str(raw_item.get("id", "")))
        time.sleep(random.uniform(1, 3))
    save_seen(new_seen)
    print(f"✅ Seeded {len(new_seen)} existing items. Now watching for NEW listings...\n")

def check_depop():
    print("🔍 Checking Depop...")
    seen_ids = load_seen()
    new_seen = set(seen_ids)
    found = 0

    for keyword in SEARCH_KEYWORDS:
        items = fetch_listings(keyword)
        for raw_item in items:
            item_id = str(raw_item.get("id", ""))
            if item_id in seen_ids or item_id in new_seen:
                continue
            new_seen.add(item_id)
            passed, reason = passes_filters(raw_item)
            if not passed:
                continue
            item = format_item(raw_item)
            if item.get("photo"):
                approved, ai_reason = check_image(item["photo"])
                if not approved:
                    continue
            print(f"  ✅ {item['title']} — £{item['price']:.2f}")
            send_alert(item)
            found += 1
        time.sleep(random.uniform(1, 3))

    save_seen(new_seen)
    if found == 0:
        print("  No new matching listings found.")
    print("✅ Check complete.\n")

# Wipe and seed on startup
open("seen_items.txt", "w").close()
seed_seen_items()

print(f"👀 Checking Depop every {CHECK_INTERVAL_SECONDS} seconds...\n")
while True:
    check_depop()
    time.sleep(CHECK_INTERVAL_SECONDS)