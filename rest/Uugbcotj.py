import requests

host = '36.50.135.242'
port = 2230
qCode = 'Uugbcotj'
msv = 'B22DCCN154'

baseUrl = f"http://{host}:{port}"

getUrl = f"{baseUrl}/api/rest/character"
postUrl = f"{baseUrl}/api/rest/character/submit"

res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()

data = res['data'].split('||')

result = []
for item in data:
    infos = item.split(' ')
    s = []
    for x in infos:
        if x.startswith('user'):
            s.append('user=[EMAIL]')
        elif x.startswith('phone'):
            s.append('phone=[PHONE]')
        elif x.startswith('token'):
            s.append("token=[TOKEN]")
        else:
            s.append(x)
    result.append(' '.join(s))

reqData = '||'.join(result)
print('reqdata: ', reqData)
req = requests.post(
    postUrl,
    json={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": res['requestId'],
        'answer': reqData
    }
)

print(req.json())
