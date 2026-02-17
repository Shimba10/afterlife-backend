from jinja2 import Environment, FileSystemLoader
from datetime import date

env = Environment(loader=FileSystemLoader("templates"))

TEMPLATES = [
    "social_security.txt",
    "bank.txt",
    "insurance.txt",
    "credit.txt",
    "employer.txt",
    "utilities.txt"
]

def generate_all_docs(person: dict):
    docs = {}

    for t in TEMPLATES:
        template = env.get_template(t)

        docs[t] = template.render(
            today=date.today(),
            name=person.get("full_name"),
            dob=person.get("date_of_birth"),
            dod=person.get("date_of_death"),
            address=person.get("address"),
            city=person.get("city"),
            state=person.get("state")
        )

    return docs
