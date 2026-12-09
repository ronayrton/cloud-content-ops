
import json
import argparse
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

SOURCE_ROOT = (
    PROJECT_ROOT.parent
    / "100-days-of-cloud-aws"
)


def get_lab_path(day):
    if not 1 <= day <= 100:
        raise ValueError(
            "O dia deve estar entre 1 e 100."
        )

    return (
        SOURCE_ROOT
        / "days"
        / f"day-{day:03d}"
        / "lab.json"
    )


def load_lab(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def get_lab(day):
    lab_path = get_lab_path(day)

    if not lab_path.exists():
        raise FileNotFoundError(
            f"Laboratorio nao encontrado: {lab_path}"
        )

    return load_lab(lab_path)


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
    print(f"Publication: {lab['publication']['status']}")

    print("=" * 50)


def main():
    parser = argparse.ArgumentParser(
        description="Leitor de laboratorios AWS"
    )

    parser.add_argument(
        "--day",
        type=int,
        required=True,
        help="Numero do desafio"
    )

    args = parser.parse_args()

    try:
        lab = get_lab(args.day)
        display_lab(lab)

    except (OSError, ValueError, KeyError) as error:
        print(f"[ERRO] {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
