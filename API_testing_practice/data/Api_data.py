# data/api_data.py

BASE_URL = "https://jsonplaceholder.typicode.com"

# Endpoints
ENDPOINTS = {
    "ALL_POSTS": "/posts",
    "SINGLE_POST": "/posts/1",
    "CREATE_POST": "/posts",
    "UPDATE_POST": "/posts/1",
    "PATCH_POST": "/posts/1",
    "DELETE_POST": "/posts/1",
    "COMMENTS_FOR_POST": "/posts/1/comments"
}

# Query Params
FILTER_BY_USER = {"userId": 1}

# Payloads
CREATE_POST_PAYLOAD = {
    "title": "My Automated Test Post",
    "body": "This post was created via automation framework",
    "userId": 1
}

UPDATE_POST_PAYLOAD = {
    "id": 1,
    "title": "Fully Updated Title",
    "body": "This is a full update via PUT",
    "userId": 1
}

PATCH_POST_PAYLOAD = {
    "title": "Patched Title Only"
}

# Headers
JSON_HEADERS = {"Content-Type": "application/json"}

# Expected
EXPECTED_STATUS = {
    "GET": 200,
    "POST": 201,
    "PUT": 200,
    "PATCH": 200,
    "DELETE": 200
}

# JSON Schemas
POST_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "integer"}
    },
    "required": ["id", "title", "body", "userId"]
}

POST_LIST_SCHEMA = {
    "type": "array",
    "items": POST_SCHEMA
}

COMMENT_SCHEMA = {
    "type": "object",
    "properties": {
        "postId": {"type": "integer"},
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "email": {"type": "string"},
        "body": {"type": "string"}
    },
    "required": ["postId", "id", "name", "email", "body"]
}

DELETE_SCHEMA = {
    "type": "object",
    "properties": {},
    "required": []
}
