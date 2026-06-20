from apscheduler.schedulers.blocking import BlockingScheduler
from database import init_db
from scraper import scrape_jobs

init_db()

scheduler = BlockingScheduler()


def scheduled_scraping_job():
    print("--------------------------------")
    print("Scheduled scraping started...")

    result = scrape_jobs(
        limit=30,
        refresh=True
    )

    print(result)
    print("Scheduled scraping finished.")
    print("--------------------------------")


scheduler.add_job(
    scheduled_scraping_job,
    "interval",
    minutes=1
)

print("Scheduler is running.")
print("It will scrape JobsNepal every 1 minutes.")
print("Press CTRL + C to stop.")

scheduled_scraping_job()

scheduler.start()