import boto3
import json
from langchain.embeddings.base import Embeddings


class TitanEmbeddings(Embeddings):

    def __init__(self):
        self.client = boto3.client(
            "bedrock-runtime",
            region_name="us-east-1"
        )

    def embed_query(self, text):

        response = self.client.invoke_model(
            modelId="amazon.titan-embed-text-v2:0",
            body=json.dumps({
                "inputText": text
            })
        )

        result = json.loads(response["body"].read())

        return result["embedding"]

    def embed_documents(self, texts):

        return [self.embed_query(t) for t in texts]