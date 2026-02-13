import boto3

#dynamodb = boto3.resource('dynamodb')
dynamodb = boto3.resource('dynamodb', region_name='us-west-1')

table = dynamodb.Table('TelemaxNetworkData')

response = table.scan()

for item in response['Items']:
    print(item)
