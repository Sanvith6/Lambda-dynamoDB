# Serverless DynamoDB Fetcher

This project demonstrates a serverless application using **AWS Lambda** to fetch data from an **Amazon DynamoDB** table. It showcases how to integrate Python (Boto3) with AWS services to retrieve specific records based on a primary key.

## 📂 Project Structure

- `lambda_function.py`: The core Python script running on AWS Lambda. It connects to DynamoDB and retrieves user data.
- `test_event.json`: A sample JSON payload used to trigger the Lambda function for testing purposes.
- **Images**: Screenshots documenting the setup specific configurations in the AWS Console.
  - `aws_lambda_function_overview.png`: Configuration overview of the Lambda function.
  - `aws_lambda_code_dynamodb_fetch.png`: The deployed code in the AWS Console editor.
  - `aws_lambda_execution_result.png`: Successful execution logs.
  - `aws_lambda_test_event.png`: The test event configuration.

## 🏗️ Architecture & Components

The architecture consists of a simple event-driven flow:

1.  **Trigger**: A Test Event (JSON) invokes the Lambda function.
2.  **AWS Lambda (`insert-to-dynamo`)**: The compute layer. It executes the Python `lambda_handler`.
    - **Runtime**: Python 3.14 (or compatible 3.x)
    - **Permissions**: Requires an IAM Role with `AmazonDynamoDBReadOnlyAccess` (or specific `GetItem` permissions).
3.  **Amazon DynamoDB (`learners` table)**: The NoSQL database storing user records.
    - **Partition Key**: `learner_id` (String)

```mermaid
graph LR
    A[Test Event / API Gateway] -->|JSON| B(AWS Lambda Function);
    B -->|Boto3 GetItem| C[(DynamoDB Table: 'learners')];
    C -->|Return Item| B;
    B -->|JSON Response| A;
```

## 🚀 How It Works

1.  The Lambda function receives an event (e.g., `{"op": "Hello"}`).
2.  It prints the operation ("op") to CloudWatch Logs for debugging.
3.  Using the `boto3` library, it connects to the `learners` DynamoDB table.
4.  It queries the table for an item where `learner_id` is `'1'`.
5.  Returns the item data and a success message as a JSON response.

## 🛠️ Setup Instructions

To retrieve this on your own AWS account:

1.  **Create DynamoDB Table**:
    - Name: `learners`
    - Partition Key: `learner_id` (String)
    - Add an item: `{ "learner_id": "1", "name": "Sanvith", ... }`
2.  **Create Lambda Function**:
    - Select "Author from scratch".
    - Runtime: Python 3.x.
    - Copy the code from `lambda_function.py`.
3.  **Permissions**:
    - Go to Configuration > Permissions.
    - Attach a policy to the Lambda execution role that allows `dynamodb:GetItem` on the `learners` table.
4.  **Test**:
    - Create a test event using content from `test_event.json`.
    - Click "Test".

## 📝 Example Output

**Response:**
```json
{
  "statusCode": 200,
  "body": "{\"message\": \"Item fetched successfully\", \"data\": {\"learner_id\": \"1\", \"name\": \"...\"}}"
}
```
