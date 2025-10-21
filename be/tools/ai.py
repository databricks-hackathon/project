from openai import OpenAI
import os
import requests
import json
try:
    from tools.system import SYSTEM_PROMPT
except ImportError:
    from system import SYSTEM_PROMPT
from dotenv import load_dotenv

load_dotenv()

# How to get your Databricks token: https://docs.databricks.com/en/dev-tools/auth/pat.html
DATABRICKS_TOKEN = os.environ.get('DATABRICKS_TOKEN')
print(DATABRICKS_TOKEN)
# Alternatively in a Databricks notebook you can use this:
# DATABRICKS_TOKEN = dbutils.notebook.entry_point.getDbutils().notebook().getContext().apiToken().get()

def ask(question: str) -> str:
    client = OpenAI(
        api_key=DATABRICKS_TOKEN,
        base_url="https://dbc-83801aa9-cf7e.cloud.databricks.com/serving-endpoints"
    )

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],
        model="databricks-gpt-oss-120b",
        max_tokens=10000
    )

    print(chat_completion.choices[0].message.content)

    return chat_completion.choices[0].message.content[1]['text']

def predict(question: str) -> str:
    # Use direct requests for this specific Databricks endpoint
    url = "https://dbc-83801aa9-cf7e.cloud.databricks.com/serving-endpoints/mas-e82973d1-endpoint/invocations"
    
    headers = {
        "Authorization": f"Bearer {DATABRICKS_TOKEN}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "input": [
            {
                "role": "user",
                "content": question
            }
        ]
    }
    
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    
    result = response.json()
    # Extract the text content from the response structure
    response_text = result["output"][0]["content"][0]["text"]

    # get the ```json ... ``` part
    try:
        json_part = response_text.split("```json")[1].split("```")[0]
    except:
        return response_text
    
    return json.loads(json_part)

# print(ask("""
#     NEWS ARTICLE: BERRI-UQAM STATION IS CLOSED FOR MAINTENANCE.
    
#     give me the stations that are affected by this in quebec, montreal. add notes for each of the stations. format should be like this:
# """))

# print(predict("""
#     NEWS ARTICLE: BERRI-UQAM STATION IS CLOSED FOR MAINTENANCE.
    
#         provide in name, lat, and lon of stations that need to accomodate for this. do NOT give any duplicates.

#         return in json format.
#         [
#             "stations": [
#                 {
#                     "name": "Station 1",
#                     "severity": "", # can be low, medium, high
#                     "lat": 40.7128,
#                     "lon": -74.0060,
#                     "num_bikes_available": 10,
#                     "num_bikes_capacity": 20,
#                     "notes": "Notes about the station"
#                 }
#             ]
#         ]
# """))