import grpc
import judge_pb2_grpc
import judge_pb2

host = '36.50.135.242'
port = 2240
qCode = 'Icnq8KeL'
msv = 'B22DCCN154'

channel = grpc.insecure_channel(f"{host}:{port}")
stub = judge_pb2_grpc.JudgeServiceStub(channel)

req = judge_pb2.JudgeRequest(
    student_code=msv,
    question_alias=qCode
)

res = stub.Request(req)

print(res)

numbers = [int(x.strip()) for x in res.data.split(",") if x.strip()]

submit_req = judge_pb2.SubmitRequest(
    student_code=msv,
    question_alias=qCode,
    request_id=res.request_id,
    answer=str(sum(numbers))
)

submit_res = stub.Submit(submit_req)

print(submit_res)