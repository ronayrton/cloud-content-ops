
REQUIRED_FIELDS = [
    "schema_version",
    "day",
    "total_days",
    "title",
    "service",
    "provider",
    "method",
    "status",
    "objective",
    "learning",
    "skills",
    "hashtags",
    "publication"
]


def validate_lab(lab):
    errors = []

    if not isinstance(lab, dict):
        return ["O laboratorio deve ser um objeto JSON."]

    # Validacao dos campos obrigatorios
    for field in REQUIRED_FIELDS:
        if field not in lab:
            errors.append(
                f"Campo obrigatorio ausente: {field}"
            )

        elif lab[field] is None or lab[field] == "":
            errors.append(
                f"Campo obrigatorio vazio: {field}"
            )

    # Validacao da versao do schema
    if lab.get("schema_version") != "1.0":
        errors.append(
            "Versao de schema nao suportada."
        )

    # Validacao do dia
    day = lab.get("day")

    if type(day) is not int or not 1 <= day <= 100:
        errors.append("Dia invalido.")

    if lab.get("total_days") != 100:
        errors.append("Total de dias invalido.")

    # Validacao do status do laboratorio
    if lab.get("status") != "completed":
        errors.append(
            "O laboratorio ainda nao foi concluido."
        )

    # Validacao dos campos de texto
    text_fields = [
        "title",
        "service",
        "provider",
        "method",
        "objective",
        "learning"
    ]

    for field in text_fields:
        value = lab.get(field)

        if not isinstance(value, str) or not value.strip():
            errors.append(f"Texto invalido: {field}")

    # Validacao das listas
    for field in ["skills", "hashtags"]:
        value = lab.get(field)

        if not isinstance(value, list) or not value:
            errors.append(f"Lista invalida: {field}")

        elif not all(
            isinstance(item, str) and item.strip()
            for item in value
        ):
            errors.append(f"Itens invalidos: {field}")

    # Validacao dos dados de publicacao
    publication = lab.get("publication")

    if not isinstance(publication, dict):
        errors.append(
            "Dados de publicacao invalidos."
        )

    return errors
