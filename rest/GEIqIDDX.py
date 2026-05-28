import requests

host = '36.50.135.242'
port = 2230
qCode = 'GEIqIDDX'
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

data = res['data']
putUrl = f"{baseUrl}/api/rest/method/{res['requestId']}"

req = requests.put(
    putUrl,
    json={
        "studentCode": msv,
        "qCode": qCode,
        'answer': {
            "id": data['id'],
            "title": data['title'],
            "status": 'done'
        }
    }
)

print(req.json())
