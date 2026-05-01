class CategoryMapper:
    def __init__(self):
        self.rules = {
            "奖杯奖牌": ["奖杯", "奖牌", "奖盘", "挂牌", "盾牌", "框式牌", "水晶"],
            "笔记本": ["笔记本", "本子", "记事本"],
            "杯具": ["杯", "保温杯", "玻璃杯", "办公杯"],
            "雨伞": ["雨伞", "伞"],
            "箱包": ["公文包", "包"],
            "打印材料": ["热转印", "打印材料", "靓膜", "转印纸"],
        }

    def map_category(self, text: str | None) -> tuple[str | None, float]:
        if not text:
            return None, 0.0
        for category, aliases in self.rules.items():
            if any(alias in text for alias in aliases):
                return category, 0.85
        return None, 0.0
