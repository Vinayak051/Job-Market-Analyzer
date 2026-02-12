from utils import fetch_soup


# -------------------------
# Helper functions
# -------------------------

def extract_labeled_value(soup, label):
    """
    Extract value next to headings like Location, Duration, Stipend, Apply by
    """
    for item in soup.select("div.other_detail_item"):
        heading = item.select_one("div.item_heading")
        body = item.select_one("div.item_body")

        if heading and body and heading.text.strip() == label:
            return body.text.strip()

    return None


def get_company_name(soup):
    # Primary location
    company = soup.select_one("div.company_name a")
    if company and company.text.strip():
        return company.text.strip()

    # Fallback: "About <Company>"
    about_heading = soup.find("h2", string=lambda x: x and x.startswith("About "))
    if about_heading:
        return about_heading.text.replace("About ", "").strip()

    return None


def get_location(soup):
    # Primary (top location section)
    location = soup.select_one("#location_names a")
    if location and location.text.strip():
        return location.text.strip()

    # Fallback (details section)
    return extract_labeled_value(soup, "Location")


def get_title(soup, job_url):
    """
    Robust title extractor (handles new + old Internshala layouts)
    """

    # ✅ CURRENT Internshala layout (most important)
    title = soup.select_one("div.heading_4_5.profile")
    if title and title.text.strip():
        return title.text.strip()

    # Older layouts
    title = soup.select_one("h1.heading_4_5")
    if title and title.text.strip():
        return title.text.strip()

    title = soup.select_one("h1")
    if title and title.text.strip():
        return title.text.strip()

    # Last-resort fallback: derive from URL slug
    slug = job_url.rstrip("/").split("/")[-1]
    slug = slug.split("at-")[0]
    return slug.replace("-", " ").title()


# -------------------------
# Main scraper
# -------------------------

def scrape_job_detail(job_url: str) -> dict:
    soup = fetch_soup(job_url)

    job_id = job_url.rstrip("/").split("/")[-1]

    data = {
        "job_id": job_id,
        "url": job_url,
        "title": None,
        "company": None,
        "location": None,
        "stipend": None,
        "duration": None,
        "apply_by": None,
        "responsibilities": None,
        "skills": None,
        "perks": None,
        "openings": None,
    }

    # -------- Title --------
    data["title"] = get_title(soup, job_url)

    # -------- Company --------
    data["company"] = get_company_name(soup)

    # -------- Structured fields --------
    data["location"] = get_location(soup)
    data["stipend"] = extract_labeled_value(soup, "Stipend")
    data["duration"] = extract_labeled_value(soup, "Duration")
    data["apply_by"] = extract_labeled_value(soup, "Apply by")

    # -------- Responsibilities --------
    about = soup.select_one("div.internship_details div.text-container")
    if about:
        data["responsibilities"] = about.get_text(separator=" ").strip()

    # -------- Skills (ONLY from Skill(s) required section) --------
    skill_heading = soup.find("h3", string=lambda x: x and "Skill(s) required" in x)
    if skill_heading:
        skill_items = skill_heading.find_next("div").select("span.round_tabs")
        if skill_items:
            data["skills"] = ", ".join(s.text.strip() for s in skill_items)

    # -------- Perks --------
    perk_heading = soup.find("h3", string=lambda x: x and "Perks" in x)
    if perk_heading:
        perk_items = perk_heading.find_next("div").select("span.round_tabs")
        if perk_items:
            data["perks"] = ", ".join(p.text.strip() for p in perk_items)

    # -------- Openings --------
    openings_heading = soup.find("h3", string=lambda x: x and "Number of openings" in x)
    if openings_heading:
        try:
            data["openings"] = int(openings_heading.find_next("div").text.strip())
        except:
            data["openings"] = None

    return data
