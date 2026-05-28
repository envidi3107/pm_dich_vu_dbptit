import requests

host = '36.50.135.242'
port = 2230
qCode = 'nsM80JZ0'
msv = 'B22DCCN154'

baseUrl = f"http://{host}:{port}"

getUrl = f"{baseUrl}/api/rest/method"

res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
)

header = res.headers
body = res.json()
data = body['data']

putUrl = f"{baseUrl}/api/rest/method/{body['requestId']}"

req = requests.patch(
    putUrl,
    headers={
        "If-Match": data['etag']
    },
    json={
        "studentCode": msv,
        "qCode": qCode,
        "answer": {
            "status": "RESOLVED",
            "etag": data['etag']
        }
    }
)

print(req.json())
