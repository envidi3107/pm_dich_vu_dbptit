import requests

host = "36.50.135.242"
port = 2230
msv = "B22DCCN154"
qCode = 'TESyVlJu'

baseUrl = f'http://{host}:{port}/api/rest/path'

res = requests.get(
    baseUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()
data: list = res['data']
result = []

for item in data:
    if item['status'] == 'OVERDUE':
        result.append(item)

result.sort(key=lambda x: -x['overdueAmount'])

url = f"{baseUrl}/{result[0].get('customerId')}"
req = requests.get(
    url,
    params={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": res['requestId'],
        "status": "OVERDUE",
        "page": result[0].get('page')
    }
)

print(req.json())