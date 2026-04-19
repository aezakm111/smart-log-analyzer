import requests

BASE = "http://localhost:5000"

print("=== GET /triggers ===")
r = requests.get(f"{BASE}/triggers")
print(r.json())

print("\n=== POST /triggers — добавляем 'срочно' ===")
r = requests.post(f"{BASE}/triggers",
    json={"name": "срочно", "weight": 15})
print(r.json())

print("\n=== GET /triggers — проверяем что добавилось ===")
r = requests.get(f"{BASE}/triggers")
print(r.json())

print("\n=== DELETE /triggers/срочно ===")
r = requests.delete(f"{BASE}/triggers/срочно")
print(r.json())

print("\n=== GET /triggers — проверяем что удалилось ===")
r = requests.get(f"{BASE}/triggers")
print(r.json())