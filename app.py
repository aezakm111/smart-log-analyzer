from flask import Flask, request, jsonify, render_template
from message import Message
from analyzer import Analyzer
from storage import Storage
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if not data or "text" not in data or "author" not in data:
        return jsonify({"error": "нужны поля text и author"}), 400

    msg    = Message(text=data["text"], author=data["author"])
    result = Analyzer().analyze(msg)

    Storage().save_json(result, "logs.json")
    logging.info(f"Анализ от '{data['author']}' | важность: {result['importance']}")

    return jsonify(result), 200


@app.route("/logs", methods=["GET"])
def get_logs():
    importance = request.args.get("importance")
    logs = Storage().read_json("logs.json")

    if importance:
        logs = [log for log in logs if log.get("importance") == importance]

    return jsonify(logs), 200


@app.route("/triggers", methods=["GET"])
def get_triggers():
    triggers = Analyzer()._load_triggers()
    result = [
        {"name": name, "weight": weight}
        for name, weight in triggers.items()
    ]
    return jsonify(result), 200


@app.route("/triggers", methods=["POST"])
def add_trigger():
    data = request.get_json()

    if not data or "name" not in data or "weight" not in data:
        return jsonify({"error": "нужны поля name и weight"}), 400

    name   = data["name"].strip().lower()
    weight = int(data["weight"])

    if not name:
        return jsonify({"error": "name не может быть пустым"}), 400

    if " " in name:
        return jsonify({"error": "триггер должен быть одним словом"}), 400

    if weight <= 0:
        return jsonify({"error": "weight должен быть больше 0"}), 400

    triggers = Analyzer()._load_triggers()
    triggers[name] = weight
    Analyzer.save_triggers(triggers)

    logging.info(f"Триггер добавлен: '{name}' с весом {weight}")
    return jsonify({"message": f"триггер '{name}' добавлен", "weight": weight}), 201


@app.route("/triggers/<name>", methods=["DELETE"])
def delete_trigger(name: str):
    triggers = Analyzer()._load_triggers()

    if name not in triggers:
        return jsonify({"error": f"триггер '{name}' не найден"}), 404

    del triggers[name]
    Analyzer.save_triggers(triggers)

    logging.info(f"Триггер удалён: '{name}'")
    return jsonify({"message": f"триггер '{name}' удалён"}), 200


if __name__ == "__main__":
    # host="0.0.0.0" — нужно для Docker, иначе контейнер недоступен снаружи.
    # debug=True — только для разработки, никогда не включать в продакшне.
    app.run(debug=True, host="0.0.0.0", port=5000)