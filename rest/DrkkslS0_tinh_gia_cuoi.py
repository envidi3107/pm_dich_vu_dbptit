import requests

host = "36.50.135.242"
port = 2230
msv = "B22DCCN154"
qCode = "DrkkslS0"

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
req = requests.post(
    postUrl,
    json={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": res["requestId"],
        "answer": {
            "name": data['name'],
            "price": data['price'],
            "taxRate": data['taxRate'],
            "discount": data['discount'],
            "finalPrice": round((data['price'] * (1 + data['taxRate'] / 100) * (1 - data['discount'] / 100)), 2)
        }
    }
).json()

print(req)