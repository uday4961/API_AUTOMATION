import logging
from data.Api_data import (
    ENDPOINTS,
    FILTER_BY_USER,
    CREATE_POST_PAYLOAD,
    UPDATE_POST_PAYLOAD,
    PATCH_POST_PAYLOAD,
    JSON_HEADERS,POST_SCHEMA,
POST_LIST_SCHEMA,
COMMENT_SCHEMA
)


class PostsPage:
    def __init__(self, api_client):
        self.api = api_client
        self.log = logging.getLogger(__name__)

    def get_all_posts(self):
        self.log.info("Fetching all posts")
        return self.api.get(ENDPOINTS["ALL_POSTS"])

    def get_single_post(self):
        self.log.info("Fetching single post (ID=1)")
        return self.api.get(ENDPOINTS["SINGLE_POST"])

    def get_posts_by_user(self, user_id=1):
        self.log.info(f"Fetching posts for userId={user_id}")
        return self.api.get(ENDPOINTS["ALL_POSTS"], params={"userId": user_id})

    def get_comments_for_post(self, post_id=1):
        endpoint = f"/posts/{post_id}/comments"
        self.log.info(f"Fetching comments for post {post_id}")
        return self.api.get(endpoint)

    def create_new_post(self):
        self.log.info("Creating new post")
        return self.api.post(ENDPOINTS["CREATE_POST"], payload=CREATE_POST_PAYLOAD)

    def update_post_full(self):
        self.log.info("Full update via PUT")
        return self.api.put(ENDPOINTS["UPDATE_POST"], payload=UPDATE_POST_PAYLOAD)

    def update_post_partial(self):
        self.log.info("Partial update via PATCH")
        return self.api.patch(ENDPOINTS["PATCH_POST"], payload=PATCH_POST_PAYLOAD)

    def delete_post(self):
        self.log.info("Deleting post")
        return self.api.delete(ENDPOINTS["DELETE_POST"])

