import boto3
import json

client = boto3.client(
    "bedrock-runtime",
    region_name="us-east-1"
)

MODEL_ID = "amazon.titan-embed-text-v2:0"


class TitanEmbeddings:

    def embed_documents(self, texts):

        embeddings = []

        for text in texts:

            body = json.dumps({"inputText": text})

            response = client.invoke_model(
                modelId=MODEL_ID,
                body=body
            )

            result = json.loads(response["body"].read())
            embeddings.append(result["embedding"])

        return embeddings

    def embed_query(self, text):

        body = json.dumps({"inputText": text})

        response = client.invoke_model(
            modelId=MODEL_ID,
            body=body
        )

        result = json.loads(response["body"].read())

        return result["embedding"]

    # 🔧 THIS FIXES YOUR ERROR
    def __call__(self, text):
        return self.embed_query(text)