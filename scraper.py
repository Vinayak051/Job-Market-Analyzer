import pandas as pd
from listing import get_job_links
from job_detail import scrape_job_detail
from utils import polite_sleep


def run_scraper(pages=3):
    all_jobs = []
    seen_ids = set()

    for page in range(1, pages + 1):
        print(f"Scraping listing page {page}")
        jobs = get_job_links(page)

        for job in jobs:
            if job["job_id"] in seen_ids:
                continue

            print(f"  → Scraping job ID {job['job_id']}")
            try:
                job_data = scrape_job_detail(
                    job_url=job["job_url"],
                    job_id=job["job_id"]
                )
                all_jobs.append(job_data)
                seen_ids.add(job["job_id"])
                polite_sleep()

            except Exception as e:
                print(f"    Failed: {e}")

    return pd.DataFrame(all_jobs)


if __name__ == "__main__":
    df = run_scraper(pages=3)
    df.to_csv("data/jobs.csv", index=False)
    print("Scraping completed. Data saved to data/jobs.csv")
