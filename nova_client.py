import boto3
import time

client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

MODEL_ID = "amazon.nova-micro-v1:0"

def nova_reason(prompt):

    for attempt in range(3):

        try:
            response = client.converse(
                modelId=MODEL_ID,
                messages=[
                    {
                        "role": "user",
                        "content": [{"text": prompt}]
                    }
                ]
            )

            return response["output"]["message"]["content"][0]["text"]

        except Exception as e:

            if "ThrottlingException" in str(e):
                print("Rate limit hit — waiting")
                time.sleep(5)
                continue

            print("Nova error:", e)
            break

    return "AI system temporarily unavailable."