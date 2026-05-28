import grpc
import judge_pb2_grpc
import judge_pb2

host = '36.50.135.242'
port = 2240
msv = 'B22DCCN154'
qCode = 'hAbCmc5b'

channel = grpc.insecure_channel(f"{host}:{port}")
stub = judge_pb2_grpc.JudgeServiceStub(channel)

req = judge_pb2.JudgeRequest(
    student_code=msv,
    question_alias=qCode
)

res = stub.Request(req)

data = res.data
words = [str(x.strip()).lower() for x in data.split(",") if x.strip()]

words.sort()

submit_req = judge_pb2.SubmitRequest(
    student_code=msv,
    question_alias=qCode,
    request_id=res.request_id,
    answer=','.join(words)
)

submit_res = stub.Submit(submit_req)

print(submit_res)