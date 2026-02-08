from bs4 import BeautifulSoup
from utils import fetch, BASE_URL


def get_job_links(page_no: int):
    url = f"{BASE_URL}/internships/page-{page_no}/"
    html = fetch(url)
    soup = BeautifulSoup(html, "html.parser")

    jobs = soup.select("div.individual_internship")
    results = []

    for job in jobs:
        job_id = job.get("internshipid")
        title_tag = job.select_one("a.job-title-href")

        if not job_id or not title_tag:
            continue

        results.append({
            "job_id": job_id,
            "job_url": BASE_URL + title_tag.get("href")
        })

    return results
