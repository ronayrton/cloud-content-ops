import argparse
import hashlib
import json

from datetime import datetime, timezone
from pathlib import Path

from lab_reader import get_lab
from validator import validate_lab


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DRAFTS_DIR = PROJECT_ROOT / "drafts"

DATA_DIR = PROJECT_ROOT / "data"

STATE_FILE = DATA_DIR / "publications.json"


def load_state():
    if not STATE_FILE.exists():
        return {}

    return json.loads(
        STATE_FILE.read_text(
            encoding="utf-8"
        )
    )


def save_state(state):
    DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    temporary_file = STATE_FILE.with_suffix(
        ".json.tmp"
    )

    temporary_file.write_text(
        json.dumps(
            state,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    temporary_file.replace(STATE_FILE)


def get_draft_path(day):
    return DRAFTS_DIR / f"day-{day:03d}.md"


def read_draft(day):
    path = get_draft_path(day)

    if not path.exists():
        raise FileNotFoundError(
            f"Rascunho nao encontrado: {path}"
        )

    return path.read_text(
        encoding="utf-8-sig"
    )


def get_content_hash(content):
    return hashlib.sha256(
        content.encode("utf-8")
    ).hexdigest()

def get_status(day):
    state = load_state()

    key = f"day-{day:03d}"

    record = state.get(key, {})

    path = get_draft_path(day)

    if not path.exists():
        return "pending"

    if record.get("status") == "approved":

        content = read_draft(day)

        current_hash = get_content_hash(content)

        if current_hash == record.get("content_hash"):
            return "approved"

    return "draft"


def show_draft(day):
    content = read_draft(day)

    print("\n" + "=" * 60)
    print(content)
    print("=" * 60 + "\n")


def display_status(day):
    status = get_status(day)

    print("=" * 50)
    print("CLOUD CONTENT OPS")
    print("=" * 50)

    print(f"Day: {day:02d}/100")
    print(f"Publication status: {status}")
    print(f"Approved: {status == 'approved'}")

    print("=" * 50)


def approve_publication(day):
    lab = get_lab(day)

    errors = validate_lab(lab)

    if errors:
        raise ValueError("; ".join(errors))

    if lab["day"] != day:
        raise ValueError(
            "Dia do laboratorio inconsistente."
        )

    if get_status(day) == "approved":
        print("[INFO] Publicacao ja aprovada.")
        return

    content = read_draft(day)

    if not content.strip():
        raise ValueError("O rascunho esta vazio.")

    print("\n" + "=" * 60)
    print(content)
    print("=" * 60 + "\n")

    confirmation = input(
        "Digite APROVAR para confirmar: "
    ).strip()

    if confirmation != "APROVAR":
        print("[INFO] Aprovacao cancelada.")
        return

    if read_draft(day) != content:
        raise ValueError(
            "O rascunho mudou durante a aprovacao."
        )

    state = load_state()

    key = f"day-{day:03d}"

    state[key] = {
        "day": day,
        "status": "approved",
        "approved": True,
        "approved_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "content_hash": get_content_hash(content),
        "scheduled_at": None,
        "buffer_post_id": None
    }

    save_state(state)

    print("[OK] Publicacao aprovada.")
    print("[INFO] Nenhuma publicacao foi enviada.")

def revoke_approval(day):
    state = load_state()

    key = f"day-{day:03d}"

    if key not in state:
        print("[INFO] Nenhuma aprovacao encontrada.")
        return

    state[key]["status"] = "draft"
    state[key]["approved"] = False
    state[key]["approved_at"] = None
    state[key]["content_hash"] = None

    save_state(state)

    print("[OK] Aprovacao revogada.")


def main():
    parser = argparse.ArgumentParser(
        description="Gerenciador de publicacoes"
    )

    parser.add_argument(
        "action",
        choices=[
            "status",
            "preview",
            "approve",
            "revoke"
        ],
        help="Acao a ser executada"
    )

    parser.add_argument(
        "--day",
        type=int,
        required=True,
        help="Numero do laboratorio"
    )

    args = parser.parse_args()

    if not 1 <= args.day <= 100:
        parser.error(
            "O dia deve estar entre 1 e 100."
        )

    try:
        if args.action == "status":
            display_status(args.day)

        elif args.action == "preview":
            show_draft(args.day)

        elif args.action == "approve":
            approve_publication(args.day)

        elif args.action == "revoke":
            revoke_approval(args.day)

    except (OSError, ValueError, KeyError) as error:
        print(f"[ERRO] {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
