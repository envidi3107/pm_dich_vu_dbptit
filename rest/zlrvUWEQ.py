import requests

host = '36.50.135.242'
port = 2230
qCode = 'zlrvUWEQ'
msv = 'B22DCCN154'

baseUrl = f"http://{host}:{port}/api/rest/header"


res = requests.get(
    baseUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
)

header  = res.headers
body = res.json()

data = body['data']

postUrl = f'{baseUrl}/submit'

req = requests.post(
    postUrl,
    headers=header,
    json={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": body['requestId']
    }
)

print(req.json())