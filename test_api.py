import requests

BASE = "http://localhost:5000"

print("=== Тест 1: POST /analyze ===")
response = requests.post(
    f"{BASE}/analyze",
    json={"text": "критично ашибка срочно", "author": "Алим"},
)
print(response.json())

print("\n=== Тест 2: GET /logs ===")
logs = requests.get(f"{BASE}/logs").json()
print(f"Всего записей: {len(logs)}")

print("\n=== Тест 3: фильтр по важности ===")
filtered = requests.get(f"{BASE}/logs", params={"importance": "Высокая"}).json()
print(f"Записей с высокой важностью: {len(filtered)}")