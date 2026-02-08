from bs4 import BeautifulSoup
from utils import fetch, safe_text


def scrape_job_detail(job_url: str, job_id: str):
    html = fetch(job_url)
    soup = BeautifulSoup(html, "html.parser")

    data = {
        "job_id": job_id,
        "job_url": job_url
    }

    # Title
    data["title"] = safe_text(soup.select_one("a#job_title, h1"))

    # Company
    data["company"] = safe_text(soup.select_one(".company-name"))

    # Location
    data["location"] = safe_text(
        soup.select_one(".locations a, .location_link")
    )

    # Stipend
    data["stipend"] = safe_text(soup.select_one(".stipend"))

    # Duration
    calendar_icon = soup.find("i", class_="ic-16-calendar")
    data["duration"] = safe_text(calendar_icon.find_next("span")) if calendar_icon else None

    # About internship
    about_heading = soup.select_one(".about_heading")
    data["about_internship"] = (
        safe_text(about_heading.find_next("div", class_="text-container"))
        if about_heading else None
    )

    # Skills
    data["skills"] = [
        safe_text(s)
        for s in soup.select(".skills_heading + .round_tabs_container .round_tabs")
    ]

    # Eligibility
    data["eligibility"] = safe_text(soup.select_one(".who_can_apply"))

    # Perks
    data["perks"] = [
        safe_text(p)
        for p in soup.select(".perks_heading + .round_tabs_container .round_tabs")
    ]

    # Openings
    openings_heading = soup.find("h3", string="Number of openings")
    data["openings"] = (
        safe_text(openings_heading.find_next("div", class_="text-container"))
        if openings_heading else None
    )

    # Company about
    data["company_about"] = safe_text(
        soup.select_one(".about_company_text_container")
    )

    # Activity
    data["activity"] = safe_text(
        soup.select_one(".activity_section")
    )

    return data
