import grpc
import judge_pb2_grpc
import judge_pb2
import math

host = '36.50.135.242'
port = 2240
msv = 'B22DCCN154'
qCode = 'e84thBrI'

channel = grpc.insecure_channel(f"{host}:{port}")
stub = judge_pb2_grpc.TypedJudgeServiceStub(channel)

req = judge_pb2.TypedJudgeRequest(
    student_code=msv,
    question_alias=qCode
)

res = stub.RequestTyped(req)

print('response: ', res)

telemetry = res.sensor_telemetry
threshold = telemetry.threshold
readings = telemetry.readings

average = float(0)
anomaly_count = int(0)

readings_temp = [x for x in readings]
readings_temp.sort(key=lambda x : x.value)
print('readings temp:', readings_temp)
for item in readings_temp:
    average += item.value
    if item.value > threshold:
        anomaly_count += 1

p95 = readings_temp[math.ceil(len(readings_temp) * 0.95) - 1]

answer = judge_pb2.SensorTelemetryAnswer(
    average=round(average / len(readings_temp), 2),
    p95=round(p95.value, 2),
    anomaly_count=anomaly_count
)

submit_req = judge_pb2.TypedSubmitRequest(
    student_code=msv,
    question_alias=qCode,
    request_id=res.request_id,
    sensor_telemetry_answer=answer
)

submit_res = stub.SubmitTyped(submit_req)

print(submit_res)