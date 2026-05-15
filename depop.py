# depop.py
from curl_cffi import requests as cffi_requests
from config import (
    DEPOP_COOKIE, MIN_PRICE, MAX_PRICE,
    GOOD_CONDITIONS, BAD_TITLE_KEYWORDS,
    MIN_SELLER_RATING, REQUIRED_BRANDS,
    BRAND_EXEMPT_KEYWORDS
)

DEPOP_API = "https://api.depop.com/api/v2/search/products/"

session = cffi_requests.Session(impersonate="chrome120")

def get_session_cookie():
    session.headers.update({
        "Accept": "application/json",
        "Accept-Language": "en-GB,en;q=0.9",
        "Referer": "https://www.depop.com/",
        "Origin": "https://www.depop.com",
        "Cookie": DEPOP_COOKIE
    })

def fetch_listings(keyword):
    params = {
        "q": keyword,
        "sort": "newlyListed",
        "limit": 30,
        "offset": 0,
        "country": "gb",
        "currency": "GBP",
        "price_min": int(MIN_PRICE),
        "price_max": int(MAX_PRICE),
    }
    try:
        response = session.get(DEPOP_API, params=params)
        if response.status_code == 403:
            print("  ⚠️ Cookie expired — sending Telegram warning")
            from telegram_bot import send_cookie_warning
            send_cookie_warning()
            return []
        if response.status_code != 200:
            print(f"  ⚠️ Bad status {response.status_code} for '{keyword}'")
            return []
        data = response.json()
        return data.get("products", [])
    except Exception as e:
        print(f"  ⚠️ Error fetching '{keyword}': {e}")
        return []

def passes_filters(item):
    title = item.get("description", "").lower()
    description = item.get("description", "").lower()
    combined = title + " " + description

    # Check brand whitelist
    brand = item.get("brandName", "").lower()
    brand_exempt = any(kw in combined for kw in BRAND_EXEMPT_KEYWORDS)
    if not brand_exempt and not any(b in brand for b in REQUIRED_BRANDS):
        return False, f"Brand not in whitelist: {brand}"

    # Check condition
    condition = item.get("condition", "").lower()
    if not any(good in condition for good in GOOD_CONDITIONS):
        return False, f"Condition: {condition}"

    # Check for bad words
    for bad_word in BAD_TITLE_KEYWORDS:
        if bad_word in combined:
            return False, f"Bad keyword: '{bad_word}'"

    # Check seller rating
    seller = item.get("seller", {})
    rating = seller.get("reviewsRating", 5.0)
    if rating is not None and float(rating) < MIN_SELLER_RATING:
        return False, f"Low seller rating: {rating}"

    return True, "OK"

def format_item(item):
    # Depop prices are in pence, divide by 100
    price_data = item.get("price", {})
    price = float(price_data.get("priceAmount", 0)) / 100

    title = item.get("description", "No title")
    slug = item.get("slug", "")
    seller = item.get("seller", {})
    seller_name = seller.get("username", "Unknown")
    seller_rating = seller.get("reviewsRating", "?")
    seller_rating_str = f"{float(seller_rating):.1f}/5" if seller_rating != "?" else "?"

    # Signals
    signals = []
    combined = title.lower() + " " + item.get("description", "").lower()
    if any(s in combined for s in ["bnwt", "brand new", "never worn", "unworn"]):
        signals.append("✨ Never worn")
    if item.get("condition", "").lower() in ["new with tags", "bnwt"]:
        signals.append("🏷️ New with tags")

    # Get photo
    pictures = item.get("pictures", [])
    photo = pictures[0].get("url", "") if pictures else ""

    return {
        "id": item.get("id", ""),
        "title": title[:80],  # Depop descriptions can be long
        "price": price,
        "url": f"https://www.depop.com/products/{slug}/",
        "brand": item.get("brandName", "Unknown"),
        "size": item.get("size", {}).get("sizeLabel", "?") if item.get("size") else "?",
        "condition": item.get("condition", "Unknown"),
        "seller": seller_name,
        "seller_rep": seller_rating_str,
        "signals": signals,
        "photo": photo,
    }