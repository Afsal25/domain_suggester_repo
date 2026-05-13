import json
import os

JSON_FILE = "data/domains.json"


def load_domains():

    if not os.path.exists(JSON_FILE):

        with open(JSON_FILE, "w") as f:
            json.dump([], f)

    with open(JSON_FILE, "r") as f:

        return json.load(f)


def save_domains(domains):

    with open(JSON_FILE, "w") as f:

        json.dump(domains, f, indent=4)


def add_domain(domain, email):

    domains = load_domains()

    for item in domains:

        if item["domain"] == domain:
            return

    domains.append({
        "domain": domain,
        "email": email
    })

    save_domains(domains)


def remove_domain(domain):

    domains = load_domains()

    domains = [d for d in domains if d["domain"] != domain]

    save_domains(domains)