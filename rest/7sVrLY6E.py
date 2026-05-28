import requests

host = "36.50.135.242"
port = 2230
msv = "B22DCCN154"
qCode = '7sVrLY6E'

baseUrl = f'http://{host}:{port}/api/rest/path'
getUrl = f'{baseUrl}'

res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()
data: list = res['data']
url = f"{getUrl}/{data[0].get('id')}"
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