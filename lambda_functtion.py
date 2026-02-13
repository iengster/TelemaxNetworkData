import json
import base64
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('TelemaxNetworkData')

def lambda_handler(event, context):
    for record in event['Records']:
        payload = base64.b64decode(record['kinesis']['data'])
        data = json.loads(payload)

        table.put_item(
            Item={
                'device_id': data['device_id'],
                'timestamp': data['timestamp'],
                'latency_ms': data['latency_ms'],
                'region': data['region']
            }
        )

    return {
        'statusCode': 200,
        'body': 'Records inserted successfully'
    }