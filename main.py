import logging
import time

from message import Message
from analyzer import Analyzer
from storage import Storage

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


def main() -> None:
    text   = input("Message: ")
    author = input("Author: ")

    msg    = Message(text, author)
    result = Analyzer().analyze(msg)

    logging.info(f"Анализ от '{author}' | важность: {result['importance']}")

    Storage().save_json(result, "logs.json")
    logging.info("Сохранено в logs.json")

    history = Storage().read_json("logs.json")
    logging.info(f"Всего записей: {len(history)}")


if __name__ == "__main__":
    main()