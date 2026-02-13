import boto3
import json
import time
from datetime import datetime
import random

#kinesis = boto3.client('kinesis', region_name='us-east-1')
kinesis = boto3.client('kinesis', region_name='us-west-1')

STREAM_NAME = 'telemex-stream'

while True:
    data = {
        "device_id": f"device-{random.randint(1,5)}",
        "timestamp": datetime.utcnow().isoformat(),
        "latency_ms": random.randint(10, 200),
        "region": "us-east-1"
    }

    kinesis.put_record(
        StreamName=STREAM_NAME,
        Data=json.dumps(data),
        PartitionKey=data["device_id"]
    )

    print("Sent:", data)
    time.sleep(2)