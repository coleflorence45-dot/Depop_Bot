


TELEGRAM_TOKEN = "8865549992:AAEJmuCGS2EOtzp0eJm-lacy7yX9Ad0jyS4"
TELEGRAM_CHAT_ID = "5513719801"

DEPOP_COOKIE = "ACTIVITY_TRACKER_PERSISTENT_SESSION_ID=f020d656-dbaf-483d-b15e-4f766037fc0e; ATPlatformType=web; NEXT_LOCALE=gb; language=en; gdpr__depop__functional=true; gdpr__google__analytics=false; gdpr__facebook__social=false; tcm={"purposes":{"Functional":true,"Analytics":true,"Advertising":true,"SaleOfInfo":false,"ForMetricsOnly":"Auto"},"timestamp":"2026-05-15T18:59:15.987Z","confirmed":true,"prompted":true,"updated":true}; g_state={"i_l":0,"i_ll":1778871558895,"i_e":{"enable_itp_optimization":0},"i_et":1778871250734}; access_token=59a6487c68cf40f8c73bf4b925d3b77ff18e344b; external_id=206476505; hashed_external_id=ee98afa10ff0d18841a2b1fa63db47f52e6379aab338ab36003cac0f382d4653; hashed_user_email=cf8874be23bdbb7276ef56275c63c79e2e412ffe2c2db8c6c3dd7e90369df738; user_id=206476505; _dd_s=aid=dabe9e87-c594-4af7-8a8a-e79481212af7&logs=0&expire=1778881092451"


SEARCH_KEYWORDS = [
    "Ted Baker dress",
    "Ted Baker midi dress",
    "Ted Baker maxi dress",
    "Ted Baker skater dress",
    "Ted Baker party dress",
    "Ted Baker scuba dress",
    "Michael Kors dress",
    "Michael Kors midi dress",
    "Michael Kors maxi dress",
    "Michael Kors party dress",
    "Michael Kors scuba dress",
    "ladies flapper dress",
    "peaky blinder dress",
    "art deco dress",
    "art deko dress",
    "fringe dress",
    "gatsby dress",
]


REQUIRED_BRANDS = [
    "ted baker",
    "michael kors",
]


BRAND_EXEMPT_KEYWORDS = [
    "art deco",
    "art deko",
    "flapper",
    "peaky blinder",
    "fringe dress",
    "gatsby",
]


MIN_PRICE = 10.0
MAX_PRICE = 15.0


GOOD_CONDITIONS = [
    "new with tags",
    "new without tags",
    "very good",
    "bnwt",
    "excellent",
]


BAD_TITLE_KEYWORDS = [
    
    "stained", "stain", "damaged", "damage", "repair",
    "marks", "mark", "fault", "faulty", "defect", "defective",
    "hole", "holes", "washing", "dry clean", "dry-clean",
    "needs cleaning", "bobbling", "pilling", "pills",
    "snag", "snagged", "snagging", "torn", "tear", "tears",
    "tearing", "rip", "ripped", "fraying", "frayed", "fray",
    "discolour", "discoloured", "discoloration", "yellowing",
    "faded", "fading", "worn", "wear", "threadbare", "moth",
    "pull", "pulled", "loose thread", "missing button",
    "broken zip", "broken zipper", "stuck zip",
    "odour", "odor", "smell", "smells", "smoky", "smoke",
    # not a dress
    "trousers", "trouser", "jeans", "top", "blouse", "shirt",
    "jumper", "cardigan", "jacket", "coat", "skirt", "shorts",
    "leggings", "blazer", "vest", "hoodie", "sweater",
    "sweatshirt", "bag", "handbag", "purse", "shoes", "boots",
    "heels", "sandals", "scarf", "belt", "hat", "earrings",
    "necklace", "bracelet", "swimsuit", "bikini", "playsuit",
    # not ladies
    "girls", "girl's", "baby", "babies", "kids", "children",
    "junior", "age ", "years", "toddler", "infant", "boys",
    # colour
    "black", "noir",
]


MIN_SELLER_RATING = 4.0  


CHECK_INTERVAL_SECONDS = 30