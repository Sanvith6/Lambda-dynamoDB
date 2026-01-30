import json
import boto3

def lambda_handler(event, context):
    """
    AWS Lambda handler function to fetch an item from DynamoDB.
    
    Triggered by a test event or API Gateway.
    Connects to the 'learners' DynamoDB table and retrieves the item with learner_id='1'.
    """
    # Log the operation if provided in the event
    print(event.get("op", "No op provided"))

    # Initialize the DynamoDB resource
    dynamodb = boto3.resource('dynamodb')
    # Connect to the specific table
    table = dynamodb.Table('learners')

    # Fetch the item from DynamoDB
    response = table.get_item(
        Key={
            'learner_id': '1'
        }
    )

    # Extract the item from the response (default to empty dict if not found)
    item = response.get('Item', {})

    # Return the result
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Item fetched successfully",
            "data": item
        })
    }
