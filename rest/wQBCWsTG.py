import requests

host = "36.50.135.242"
port = 2230
msv = "B22DCCN154"
qCode = 'wQBCWsTG'

baseUrl = f'http://{host}:{port}/api/rest/path'

res = requests.get(
    baseUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()
data: list = res['data']
url = f"{baseUrl}/{data[0].get('id')}"
req = requests.get(
    url,
    params={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": res['requestId'],
        "currency": "USD"
    }
)

print(req.json())