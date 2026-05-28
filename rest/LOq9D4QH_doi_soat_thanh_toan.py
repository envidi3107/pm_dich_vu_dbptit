import requests

host = "36.50.135.242"
port = 2230
msv = "B22DCCN154"
qCode = "LOq9D4QH"

baseUrl = f"http://{host}:{port}"
getUrl = f"{baseUrl}/api/rest/data"
postUrl = f"{baseUrl}/api/rest/data/submit"

res = requests.get(
    getUrl,
    params={
        "studentCode": msv,
        "qCode": qCode
    }
).json()

capturedTotal = float(0)
refundedTotal = float(0)
sum = 0
for trans in res['data']:
    status = trans['status']
    amount = trans['amount']

    if status == "CAPTURED":
        capturedTotal += amount
    elif status == "REFUNDED":
        refundedTotal += amount
    elif status == "FAILED":
        sum += 1

req = requests.post(
    postUrl,
    json={
        "studentCode": msv,
        "qCode": qCode,
        "requestId": res["requestId"],
        "answer": {
            "capturedTotal": round(capturedTotal, 2),
            "refundedTotal": round(refundedTotal, 2),
            "netTotal": round(capturedTotal - refundedTotal, 2),
            "failedCount": sum
        }
    }
).json()

print(req)