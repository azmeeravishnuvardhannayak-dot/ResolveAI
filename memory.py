import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv(override=True)

BANK_ID = os.getenv("HINDSIGHT_BANK_ID")


def get_client():
    return Hindsight(
        base_url=os.getenv("HINDSIGHT_API_URL"),
        api_key=os.getenv("HINDSIGHT_API_KEY")
    )


def save_memory(content):
    with get_client() as client:
        client.retain(
            bank_id=BANK_ID,
            content=content,
            retain_async=False
        )


def recall_memory(query):
    with get_client() as client:
        response = client.recall(
            bank_id=BANK_ID,
            query=query,
            max_tokens=2000
        )

        return [item.text for item in response.results]