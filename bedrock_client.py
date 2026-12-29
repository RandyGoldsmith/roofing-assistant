import boto3
from pprint import pprint

MODEL_ID = "us.amazon.nova-lite-v1:0"
REGION = "us-east-1"

client = boto3.client("bedrock-runtime", region_name=REGION)

def ask_model(question: str) -> str:
    response = client.converse(
        modelId=MODEL_ID,
        messages=[{"role": "user", "content": [{"text": question}]}],
        inferenceConfig={"maxTokens": 300, "temperature": 0.2},
    )
    return response['output']['message']['content'][0]['text']
    