import requests

host = '36.50.135.242'
port = 2230
qCode = 'jBuzr3sR'
msv = 'B22DCCN154'

baseUrl = f"http://{host}:{port}"

getUrl = f"{baseUrl}/api/rest/header"
postUrl = f"{baseUrl}/api/rest/header/submit"
res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
)

header = res.headers.get("X-Checksum")
data = res.json()

print('res: ', header)
print('data:', data)

req = requests.post(
    postUrl,
    headers=res.headers,
    json={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": data['requestId'],
        "header": header
    }
)

print(req.json(), req.headers)