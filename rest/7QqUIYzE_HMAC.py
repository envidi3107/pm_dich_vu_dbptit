import requests
import hmac
import hashlib

host = '36.50.135.242'
port = 2230
qCode = '7QqUIYzE'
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

nonce = data['nonce']
events = data['events']
signingKey = data['signingKey']

payload = f"{nonce}:{'|'.join(events)}:{msv.upper()}"
signature = hmac.new(
    signingKey.encode("utf-8"),
    payload.encode('utf-8'),
    hashlib.sha256
).hexdigest()

postUrl = f'{baseUrl}/submit'

req = requests.post(
    postUrl,
    headers={
        'X-Signature': signature 
    },
    json={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": body['requestId']
    }
)

print(req.json())