import json


class FileLoader:

    def load_json(self, file_path):

        with open(file_path, "r") as file:
            return json.load(file)

    def save_json(self, file_path, data):

        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)


if __name__ == "__main__":

    loader = FileLoader()

    loader.save_json(
        "users.json",
        [
            {"id": 1, "name": "John"},
            {"id": 2, "name": "David"}
        ]
    )

    print(loader.load_json("users.json"))

    print(loader.load_json("missing.json"))
