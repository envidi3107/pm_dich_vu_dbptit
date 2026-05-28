import grpc
import gRPC.sum_of_int.judge_pb2 as judge_pb2
import gRPC.sum_of_int.judge_pb2_grpc as judge_pb2_grpc

host = "36.50.135.242"
port = 2240

student_code = "B22DCCN154"
question_alias = "Icnq8KeL"

channel = grpc.insecure_channel(f"{host}:{port}") # tạo kết nối không bảo mật
stub = judge_pb2_grpc.JudgeServiceStub(channel) # tạo client, gọi hàm qua stub này

# 1. Gọi Request
req = judge_pb2.JudgeRequest(
    student_code=student_code,
    question_alias=question_alias
)

res = stub.Request(req)

print("request_id:", res.request_id)
print("data:", res.data)

# 2. Tách chuỗi số và tính tổng
numbers = [int(x.strip()) for x in res.data.split(",") if x.strip()]
total = sum(numbers)

answer = str(total)

print("answer:", answer)

# 3. Gửi Submit
submit_req = judge_pb2.SubmitRequest(
    student_code=student_code,
    question_alias=question_alias,
    request_id=res.request_id,
    answer=answer
)

submit_res = stub.Submit(submit_req)

print(submit_res)