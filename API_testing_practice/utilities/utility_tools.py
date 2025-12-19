import os
import json
from datetime import datetime
from jsonschema import validate
from jsonschema.exceptions import ValidationError


class CommonUtils:
    @staticmethod
    def validate_schema(response_data, schema):
        try:
            if isinstance(response_data, list):
                for item in response_data:
                    validate(instance=item, schema=schema)
            else:
                validate(instance=response_data, schema=schema)
        except ValidationError as e:
            raise AssertionError(f"Schema validation error: {e.message}")
    # --------------------------------------------------
    # UNIQUE NAME
    # --------------------------------------------------
    @staticmethod
    def get_unique_name():
        return datetime.now().strftime("%d_%m_%Y_%H_%M_%S")

    # --------------------------------------------------
    # LOG FOLDER CREATION
    # --------------------------------------------------
    @staticmethod
    def create_unique_folder_logs():
        logs_path = os.path.join(os.getcwd(), "logs")
        os.makedirs(logs_path, exist_ok=True)

        unique_folder_path = os.path.join(logs_path, CommonUtils.get_unique_name())
        os.makedirs(unique_folder_path, exist_ok=True)
        return unique_folder_path

    # --------------------------------------------------
    # READ JSON FILE
    # --------------------------------------------------
    @staticmethod
    def read_json_content(filename):
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
