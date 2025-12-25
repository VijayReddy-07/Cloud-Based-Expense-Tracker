import json
import boto3
import uuid
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Expenses')

def lambda_handler(event, context):
    try:
        # ✅ API Gateway (non-proxy) sends body directly
        amount = event.get("amount")
        category = event.get("category")
        date = event.get("date")

        if not amount or not category or not date:
            return {
                "statusCode": 400,
                "headers": {
                    "Access-Control-Allow-Origin": "*"
                },
                "body": json.dumps({"error": "amount, category, date are required"})
            }

        expense_id = str(uuid.uuid4())

        table.put_item(
            Item={
                "expense_id": expense_id,
                "amount": Decimal(str(amount)),
                "category": category,
                "date": date
            }
        )

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "message": "Expense added successfully",
                "expense_id": expense_id
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"error": str(e)})
        }