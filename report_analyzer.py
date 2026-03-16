from dotenv import load_dotenv
load_dotenv()

import boto3
import json
import re
import os
import io
from PIL import Image

bedrock = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

VISION_MODEL = "amazon.nova-lite-v1:0"


def analyze_medical_report(image_path):

    if not image_path or not os.path.exists(image_path):
        return {"error": "Please upload a report image"}

    try:

        # Convert image to JPEG
        image = Image.open(image_path).convert("RGB")

        buffer = io.BytesIO()
        image.save(buffer, format="JPEG")
        image_bytes = buffer.getvalue()

        prompt = """
Extract medical values from this report.

Find if present:

Blood Pressure (systolic and diastolic)
Blood Sugar
Cholesterol

Return JSON ONLY like this:

{
"systolic_bp": number,
"diastolic_bp": number,
"blood_sugar": number,
"cholesterol": number
}

If any value is missing return null.
"""

        response = bedrock.converse(
            modelId=VISION_MODEL,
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

        content = response["output"]["message"]["content"][0]["text"]

        match = re.search(r"\{.*\}", content, re.DOTALL)

        if match:
            return json.loads(match.group())

        return {"error": "Could not parse report values"}

    except Exception as e:
        print("Report Analyzer Error:", e)
        return {"error": "Error analyzing report"}