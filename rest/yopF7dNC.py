import requests

host = '36.50.135.242'
port = 2230
qCode = 'yopF7dNC'
msv = 'B22DCCN154'

baseUrl = f"http://{host}:{port}"

getUrl = f"{baseUrl}/api/rest/method"

res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()
putUrl = f"{baseUrl}/api/rest/method/{res['requestId']}"

req = requests.put(
    putUrl,
    json={
        "studentCode": msv,
        "qCode": qCode,
        "answer": {
            "status": "ACTIVE",
            "activatedBy": "B22DCCN154",
            **res['data']
        }
    }
)

print(req.json())
