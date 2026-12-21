import json
import urllib.request

URL = "http://localhost:8080/api/vehiculos"

def request(url, method="GET", data=None):
    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode() if data else None,
        headers={"Content-Type": "application/json"},
        method=method
    )
    with urllib.request.urlopen(req) as r:
        return r.status, json.load(r)

status, registro = request(URL, "POST", {
    "placa": "TEST-CI",
    "peso": 10000
})
assert status == 201
id = registro["id"]
print("POST: OK")

try:
    status, registros = request(URL)
    assert status == 200
    assert any(v["id"] == id for v in registros)
    print("GET: OK")

    status, registro = request(f"{URL}/{id}", "PUT", {
        "placa": "TEST-CI",
        "peso": 11000
    })
    assert status == 200
    assert float(registro["peso"]) == 11000
    print("PUT: OK")
finally:
    status, _ = request(f"{URL}/{id}", "DELETE")
    assert status == 200
    print("DELETE: OK")

print("Prueba de integracion exitosa")
