import json
import boto3

# DynamoDB setup
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Expenses')

def lambda_handler(event, context):
    try:
        # Get expense_id from path parameter
        expense_id = event['pathParameters']['expense_id']

        # Delete item from DynamoDB
        table.delete_item(
            Key={
                'expense_id': expense_id
            }
        )

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({
                "message": "🗑️ Expense deleted successfully",
                "expense_id": expense_id
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }