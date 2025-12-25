import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('EventRegistrations')

def lambda_handler(event, context):
    response = table.scan()
    items = response.get('Items', [])

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",  # important for CORS
            "Access-Control-Allow-Headers": "Content-Type"
        },
        "body": json.dumps(items)
    }

