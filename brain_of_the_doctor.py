from dotenv import load_dotenv
load_dotenv()

import os
import io
import boto3
from PIL import Image

from nova_client import nova_reason

# -----------------------------
# Bedrock Client
# -----------------------------
bedrock = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

VISION_MODEL = "amazon.nova-lite-v1:0"


# -----------------------------
# Image + Query Analysis
# -----------------------------
def analyze_image_with_query(query, image_path):

    if not image_path or not os.path.exists(image_path):
        return "Please upload a valid medical image."

    try:

        # -----------------------------
        # Convert Image → JPEG
        # -----------------------------
        image = Image.open(image_path).convert("RGB")

        buffer = io.BytesIO()
        image.save(buffer, format="JPEG")

        image_bytes = buffer.getvalue()

        # -----------------------------
        # STEP 1: Image understanding
        # Nova Lite
        # -----------------------------
        vision_response = bedrock.converse(
            modelId=VISION_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": "Analyze this medical image and describe any abnormalities or findings."
                        },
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

        image_description = vision_response["output"]["message"]["content"][0]["text"]

        # -----------------------------
        # STEP 2: Medical reasoning
        # Nova Micro
        # -----------------------------
        prompt = f"""
You are a professional medical doctor.

Patient message:
{query}

Medical image analysis:
{image_description}

Provide:
Diagnosis
Medication
Advice

Write in clear medical language.
Do not use bullet points.
Respond as a real doctor speaking to a patient.
"""

        response = nova_reason(prompt)

        return response

    except Exception as e:
        print("Nova Vision Error:", e)
        return "An error occurred while analyzing the image."