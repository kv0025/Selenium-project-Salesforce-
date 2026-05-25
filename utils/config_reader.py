import json

with open("config/config.json") as file:
    config = json.load(file)

USERNAME = config["username"]
PASSWORD = config["password"]
URL = config["url"]