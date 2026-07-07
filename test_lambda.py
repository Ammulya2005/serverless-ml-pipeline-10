import json
from lambda_function import lambda_handler

with open("event.json") as file:
    event = json.load(file)

response = lambda_handler(event, None)

print(response)