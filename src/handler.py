"""
Simple AWS Lambda handler for a user API.
"""

import json


def lambda_handler(event, context):
    """
    Entry point for Lambda function.
    """
    http_method = event.get("httpMethod")

    if http_method == "GET":
        return get_users()

    if http_method == "POST":
        return create_user(event)

    return {
        "statusCode": 405,
        "body": json.dumps({"message": "Method Not Allowed"})
    }


def get_users():
    """
    Return a list of users (mock data).
    """
    users = [
        {"id": 1, "name": "Alice"},
        {"id": 2, "name": "Bob"}
    ]

    return {
        "statusCode": 200,
        "body": json.dumps(users)
    }


def create_user(event):
    """
    Create a new user (mock implementation).
    """
    body = json.loads(event.get("body", "{}"))
    user_name = body.get("name", "Unknown")

    return {
        "statusCode": 201,
        "body": json.dumps({
            "message": f"User '{user_name}' created successfully"
        })
    }
