import requests

host = "36.50.135.242"
port = 2230
msv = "B22DCCN154"
qCode = "ZbkTtF6V"

baseUrl = f"http://{host}:{port}"
getUrl = f"{baseUrl}/api/rest/object"
postUrl = f"{baseUrl}/api/rest/object/submit"

res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()


data = res['data']

quotes: list = data['quotes']
temp = []
for i in range(0, len(quotes)):
    item = quotes[i]
    if item['etaDays'] <= data['maxEtaDays']:
        totalFee = float(0)
        totalFee += (item['baseFee'] + data['weightKg'] * item['perKgFee'])
        quotes[i]['totalFee'] = round(totalFee, 2)
        temp.append(quotes[i])

print('temp truoc: ', temp)

temp.sort(key=lambda x: (x['totalFee'], -x['reliability']))

print('temp sau: ', temp)

req = requests.post(
    postUrl,
    json={
        "studentCode": msv,
        "qCode": qCode, 
        "requestId": res["requestId"],
        "answer": {
            "totalFee": temp[0]['totalFee'],
            "carrier": temp[0]['carrier'],
            "etaDays": temp[0]['etaDays']
        }
    }
).json()

print(req)