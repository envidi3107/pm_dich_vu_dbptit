import grpc
import judge_pb2
import judge_pb2_grpc

host = "36.50.135.242"
port = 2240

student_code = "B22DCCN154"
q_code = "qj3HM95T"

channel = grpc.insecure_channel(f"{host}:{port}")
stub = judge_pb2_grpc.TypedJudgeServiceStub(channel)

# Request
request = judge_pb2.TypedJudgeRequest(
    student_code=student_code,
    question_alias=q_code
)

response = stub.RequestTyped(request)

print("Response:")
print(response)

request_id = response.request_id
transactions = response.transaction_risk_batch.transactions

high_risk_transaction_ids = []
total_high_risk_amount = 0.0

for tx in transactions:
    need_review = (
        tx.amount >= 5000
        or tx.chargeback_count >= 2
        or (tx.new_device and tx.country != "VN")
    )

    if need_review:
        high_risk_transaction_ids.append(tx.transaction_id)
        total_high_risk_amount += tx.amount

total_high_risk_amount = round(total_high_risk_amount, 2)

print("High risk IDs:", high_risk_transaction_ids)
print("Review count:", len(high_risk_transaction_ids))
print("Total amount:", total_high_risk_amount)

# Submit
answer = judge_pb2.TransactionRiskAnswer(
    high_risk_transaction_ids=high_risk_transaction_ids,
    review_count=len(high_risk_transaction_ids),
    total_high_risk_amount=total_high_risk_amount
)

submit_request = judge_pb2.TypedSubmitRequest(
    student_code=student_code,
    question_alias=q_code,
    request_id=request_id,
    transaction_risk_answer=answer
)

submit_response = stub.SubmitTyped(submit_request)

print("Submit response:")
print(submit_response)