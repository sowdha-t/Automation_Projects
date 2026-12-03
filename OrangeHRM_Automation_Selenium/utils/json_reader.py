import json

class JsonReader:
    @staticmethod
    def read_json(json_file_path):
        try:
            with open(json_file_path,encoding="utf-8") as json_data:
                data = json.load(json_data)
        except FileNotFoundError:
            raise FileNotFoundError(f"Json file not found in the path:{json_file_path}:")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid Json File format in {json_file_path}:{e}") from e

        return data


