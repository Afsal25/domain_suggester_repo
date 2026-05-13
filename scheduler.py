from apscheduler.schedulers.background import BackgroundScheduler

from json_manager import load_domains, remove_domain

from domain_checker import check_domain

from email_sender import send_email

from config import CHECK_INTERVAL


def start_scheduler():

    scheduler = BackgroundScheduler()

    def check_saved_domains():

        domains = load_domains()

        print("Checking domains...")

        for item in domains:

            domain = item["domain"]

            email = item["email"]

            available = check_domain(domain)

            if available:

                send_email(domain, email)

                remove_domain(domain)

                print(f"{domain} is now available")

    scheduler.add_job(
        check_saved_domains,
        'interval',
        seconds=CHECK_INTERVAL
    )

    scheduler.start()