import re


class FieldNormalizer:
    def normalize_name(self, raw_name: str | None) -> str | None:
        if not raw_name:
            return None
        name = raw_name.strip()
        name = re.sub(r"\s+", " ", name)
        name = re.sub(r"^[0-9]+[.\-、_]?", "", name)
        return name or None

    def normalize_model_code(self, code: str | None) -> str | None:
        return code.upper().strip() if code else None
