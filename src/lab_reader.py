import json
from pathlib import Path


def load_lab(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def display_lab(lab):
    print("=" * 50)
    print("CLOUD CONTENT OPS")
    print("=" * 50)

    print(f"Day: {lab['day']:02d}/{lab['total_days']}")
    print(f"Title: {lab['title']}")
    print(f"Service: {lab['service']}")
    print(f"Region: {lab['region']}")
    print(f"Method: {lab['method']}")
    print(f"Lab status: {lab['status']}")

    publication = lab["publication"]

    print(f"Publication: {publication['status']}")
    print(f"Approved: {publication['approved']}")

    print("=" * 50)


if __name__ == "__main__":

    projects_dir = Path(__file__).resolve().parents[2]

    lab_path = (
        projects_dir
        / "100-days-of-cloud-aws"
        / "days"
        / "day-001"
        / "lab.json"
    )

    lab = load_lab(lab_path)

    display_lab(lab)