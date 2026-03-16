import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

MODEL_ID = "amazon.nova-lite-v1:0"


def analyze_image(image_path, prompt):

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    response = client.converse(
        modelId=MODEL_ID,
        messages=[
            {
                "role": "user",
                "content": [
                    {"text": prompt},
                    {
                        "image": {
                            "format": "jpeg",
                            "source": {"bytes": image_bytes}
                        }
                    }
                ]
            }
        ]
    )

    return response["output"]["message"]["content"][0]["text"]