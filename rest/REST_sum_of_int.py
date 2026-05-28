import requests

host = '36.50.135.242'
port = 2230
qCode = 'nkiduVLv'
msv = 'B22DCCN154'

baseUrl = f"http://{host}:{port}"

getUrl = f"{baseUrl}/api/rest/data"
portUrl = f"{baseUrl}/api/rest/data/submit"

res = requests.get(
    getUrl, 
    params= {
        "studentCode": msv,
        "qCode": qCode
    }
).json()

print(res)

req = requests.post(
    portUrl, 
    json={
        "requestId": res['requestId'],
        "answer": sum(res['data']),
        "studentCode": msv,
        "qCode": qCode
    }
)

print(req.json())