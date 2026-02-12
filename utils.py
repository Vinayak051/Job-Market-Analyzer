import time
import random
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Connection": "keep-alive",
}

BASE_URL = "https://internshala.com"


# -------------------------
# Rate limiting
# -------------------------

def polite_sleep(min_sec=2, max_sec=4):
    """Sleep randomly to avoid getting blocked"""
    time.sleep(random.uniform(min_sec, max_sec))


# -------------------------
# Network helpers
# -------------------------

def fetch(url, timeout=15, sleep=True):
    """
    Fetch raw HTML from a URL
    """
    if sleep:
        polite_sleep()

    response = requests.get(url, headers=HEADERS, timeout=timeout)
    response.raise_for_status()
    return response.text


def fetch_soup(url, timeout=15, sleep=True):
    """
    Fetch URL and return BeautifulSoup object
    """
    html = fetch(url, timeout=timeout, sleep=sleep)
    return BeautifulSoup(html, "html.parser")


# -------------------------
# Parsing helpers
# -------------------------

def safe_text(element):
    """
    Safely extract cleaned text from a BS4 element
    """
    return element.get_text(" ", strip=True) if element else None
