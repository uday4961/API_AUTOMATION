import pytest
import logging
from pages.api_page import PostsPage
from utilities.utility_tools import CommonUtils
from data.Api_data import (ENDPOINTS, FILTER_BY_USER,CREATE_POST_PAYLOAD,UPDATE_POST_PAYLOAD,
    PATCH_POST_PAYLOAD,JSON_HEADERS,POST_SCHEMA,POST_LIST_SCHEMA,COMMENT_SCHEMA)

# Configure logging once
logging.basicConfig(
    filename="api_test.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

@pytest.mark.api
class TestPostsAPI:
    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.posts = PostsPage(api_client)

    def log_and_validate(self, test_name, response, status_code, expected_status, schema=None):
        """
        Helper method to log info and validate schema
        """
        logging.info(f"Running test: {test_name}")
        logging.info(f"Status Code: {status_code}")
        logging.info(f"Response: {response}")
        assert status_code == expected_status
        if schema:
            CommonUtils.validate_schema(response, schema)
        logging.info(f"{test_name} passed ✅\n")

    def test_get_single_post(self):
        response, status_code = self.posts.get_single_post()
        self.log_and_validate("test_get_single_post", response, status_code, EXPECTED_STATUS["GET"], POST_SCHEMA)

    def test_get_all_posts(self):
        response, status_code = self.posts.get_all_posts()
        assert isinstance(response, list)
        assert len(response) == 100
        self.log_and_validate("test_get_all_posts", response, status_code, EXPECTED_STATUS["GET"], POST_SCHEMA)

    def test_filter_posts_by_user(self):
        response, status_code = self.posts.get_posts_by_user()
        assert isinstance(response, list)
        for post in response:
            assert post["userId"] == 1
        self.log_and_validate("test_filter_posts_by_user", response, status_code, EXPECTED_STATUS["GET"], POST_SCHEMA)

    def test_get_comments_for_post(self):
        response, status_code = self.posts.get_comments_for_post()
        assert isinstance(response, list)
        self.log_and_validate("test_get_comments_for_post", response, status_code, EXPECTED_STATUS["GET"])

    def test_create_post(self):
        response, status_code = self.posts.create_new_post()
        self.log_and_validate("test_create_post", response, status_code, EXPECTED_STATUS["POST"], POST_SCHEMA)

    def test_update_post_put(self):
        response, status_code = self.posts.update_post_full()
        assert response["id"] == 1
        self.log_and_validate("test_update_post_put", response, status_code, EXPECTED_STATUS["PUT"], POST_SCHEMA)

    def test_patch_post(self):
        response, status_code = self.posts.update_post_partial()
        assert "title" in response
        self.log_and_validate("test_patch_post", response, status_code, EXPECTED_STATUS["PATCH"], POST_SCHEMA)

    def test_delete_post(self):
        response, status_code = self.posts.delete_post()
        self.log_and_validate("test_delete_post", response, status_code, EXPECTED_STATUS["DELETE"], schema=None)

