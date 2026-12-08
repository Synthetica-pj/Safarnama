import os
from decimal import Decimal


# The team approved 276.4990 PKR per USD for the demo on 7 December 2026.
# It uses the State Bank of Pakistan's indicative selling rate from 4 December 2026.
USD_TO_PKR = Decimal(os.environ.get("USD_TO_PKR", "276.4990"))
# Per traveler and per day, used for guided package estimates in the demo.
GUIDE_DAILY_USD = Decimal("20")
RATE_SOURCE = "https://www.sbp.org.pk/assets/document/weighted-average-customer-exchange-rates-04-Decemeber-2026.pdf"
FORMSPREE_ID = os.environ.get("FORMSPREE_ID", "")
CONSULTANCY_EMAIL = os.environ.get("CONSULTANCY_EMAIL", "").strip()
MAX_FORM_BYTES = 3_800_000
MAX_PHOTO_BYTES = 1_000_000
MAX_PHOTOS = 3
MAX_GUEST_POSTS = 16
BLOCKED_WORDS = {"spam", "scam"}
