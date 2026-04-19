from rapidfuzz import fuzz
import json

TRIGGERS_FILE = "triggers.json"

DEFAULT_TRIGGERS = {
    "ошибка": 10,
    "критично": 20,
    "внимание": 5,
}


class Analyzer:
    def __init__(self) -> None:
        self.triggers: dict[str, int] = self._load_triggers()

    def _load_triggers(self) -> dict[str, int]:
        # _ в начале — приватный метод, не вызывать снаружи.
        try:
            with open(TRIGGERS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return DEFAULT_TRIGGERS.copy()
            # .copy() важен — без него все объекты делили бы один словарь в памяти.

    @staticmethod
    def save_triggers(triggers: dict[str, int]) -> None:
        # @staticmethod — не использует self, вызывается как Analyzer.save_triggers().
        with open(TRIGGERS_FILE, "w", encoding="utf-8") as f:
            json.dump(triggers, f, ensure_ascii=False, indent=4)

    def count_words(self, text: str) -> int:
        return len(text.split())

    def count_chars(self, text: str) -> int:
        return len(text.strip())

    def find_triggers(self, text: str) -> list[str]:
        words = text.lower().split()
        found = []
        for trigger in self.triggers:
            for word in words:
                if fuzz.ratio(word, trigger) >= 80:
                    found.append(trigger)
                    break
        return found

    def get_importance(self, found_triggers: list[str]) -> str:
        total_weight = sum(self.triggers[t] for t in found_triggers)
        if total_weight <= 10:
            return "Низкая"
        elif total_weight <= 20:
            return "Средняя"
        return "Высокая"

    def analyze(self, message: "Message") -> dict:
        found = self.find_triggers(message.text)
        return {
            "words":      self.count_words(message.text),
            "chars":      self.count_chars(message.text),
            "triggers":   found,
            "importance": self.get_importance(found),
            "message":    message.text,
            "author":     message.author,
            "date":       message.date.isoformat(),
        }