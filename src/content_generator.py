import argparse
from pathlib import Path

from lab_reader import get_lab
from validator import validate_lab


PROJECT_ROOT = Path(__file__).resolve().parents[1]

TEMPLATE_PATH = (
    PROJECT_ROOT
    / "templates"
    / "linkedin_post.txt"
)

DRAFTS_DIR = PROJECT_ROOT / "drafts"


def load_template():
    return TEMPLATE_PATH.read_text(
        encoding="utf-8-sig"
    )


def generate_content(lab):
    template = load_template()

    skills = "\n".join(
        f"- {skill}"
        for skill in lab["skills"]
    )

    hashtags = " ".join(
        f"#{tag.lstrip('#')}"
        for tag in lab["hashtags"]
    )

    content = template.format(
        provider=lab["provider"],
        day=lab["day"],
        total_days=lab["total_days"],
        title=lab["title"],
        service=lab["service"],
        objective=lab["objective"],
        method=lab["method"],
        skills=skills,
        learning=lab["learning"],
        hashtags=hashtags
    )

    return content


def save_draft(day, content):
    DRAFTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        DRAFTS_DIR
        / f"day-{day:03d}.md"
    )

    with output_path.open(
        "x",
        encoding="utf-8"
    ) as file:
        file.write(content)

    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Gerador de conteudo para LinkedIn"
    )

    parser.add_argument(
        "--day",
        type=int,
        required=True,
        help="Numero do laboratorio"
    )

    parser.add_argument(
        "--preview",
        action="store_true",
        help="Exibe o conteudo sem salvar"
    )

    args = parser.parse_args()

    try:
        lab = get_lab(args.day)

        errors = validate_lab(lab)

        if errors:
            print("[ERRO] Falha na validacao.")

            for error in errors:
                print(f" - {error}")

            return 1

        if lab["day"] != args.day:
            raise ValueError(
                "O dia do JSON nao corresponde ao solicitado."
            )

        content = generate_content(lab)

        print("[OK] Laboratorio carregado.")
        print("[OK] Dados validados.")
        print("[OK] Conteudo gerado.")

        if args.preview:
            print("\n" + "=" * 60)
            print(content)
            print("=" * 60)

            print("[INFO] Nenhum arquivo foi criado.")

        else:
            output_path = save_draft(
                args.day,
                content
            )

            print(f"[OK] Rascunho salvo: {output_path}")
            print("[PENDENTE] Aguardando revisao humana.")

    except FileExistsError:
        print("[ERRO] O rascunho ja existe.")
        print("[INFO] Nenhum arquivo foi sobrescrito.")
        return 1

    except (OSError, ValueError, KeyError) as error:
        print(f"[ERRO] {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
