import re


class PriceNormalizer:
    def normalize(self, value: str | float | int | None) -> float | None:
        if value is None:
            return None
        if isinstance(value, (int, float)):
            return float(value)
        m = re.search(r"\d+(?:\.\d+)?", value.replace(',', ''))
        return float(m.group(0)) if m else None
