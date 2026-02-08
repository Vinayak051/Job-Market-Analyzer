import time
import random
import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9",
}

BASE_URL = "https://internshala.com"


def fetch(url, timeout=10):
    response = requests.get(url, headers=HEADERS, timeout=timeout)
    response.raise_for_status()
    return response.text


def safe_text(element):
    return element.get_text(" ", strip=True) if element else None


def polite_sleep(min_sec=2, max_sec=4):
    time.sleep(random.uniform(min_sec, max_sec))
