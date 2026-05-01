class UnitNormalizer:
    UNIT_ALIASES = {
        "个": "piece",
        "件": "piece",
        "套": "set",
        "箱": "box",
        "平方米": "sqm",
        "㎡": "sqm",
    }

    def normalize(self, unit: str | None) -> str | None:
        if not unit:
            return None
        return self.UNIT_ALIASES.get(unit.strip(), unit.strip())
