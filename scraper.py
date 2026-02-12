from listing import get_job_links
from job_detail import scrape_job_detail
from db import create_table, insert_job

def main():
    create_table()

    TOTAL_PAGES = 221
    for page in range(1, TOTAL_PAGES + 1):
        print(f"[+] Page {page}")
        links = get_job_links(page)

        for link in links:
            try:
                job = scrape_job_detail(link["job_url"])
                insert_job(job)
                print(f"  ✔ Saved {job['job_id']}")
            except Exception as e:
                print(f"  ✖ Failed {link['job_url']} | {e}")

if __name__ == "__main__":
    main()
