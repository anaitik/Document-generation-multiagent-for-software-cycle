import boto3
import json
import os
from typing import List, Dict, Any


class NovaClient:
    def __init__(self):
        self.bedrock = boto3.client(
            service_name='bedrock-runtime',
            region_name=os.getenv("AWS_REGION", "us-east-1")
        )

    def invoke_nova_lite(self, system_prompt: str, messages: List[Dict]) -> str:
        """Invoke Nova 2 Lite for text generation."""
        try:
            body = {
                "schemaVersion": "messages-v1",
                "system": system_prompt,
                "messages": messages,
                "inferenceConfig": {
                    "maxTokens": 4096,
                    "temperature": 0.3,
                    "topP": 0.9
                }
            }

            response = self.bedrock.invoke_model(
                modelId="amazon.nova-lite-v1:0",
                body=json.dumps(body)
            )

            response_body = json.loads(response['body'].read())
            return response_body['output']['message']['content'][0]['text']
        except Exception as e:
            print(f"Error invoking Nova: {e}")
            return f"Error: {str(e)}"

    def generate_multimodal_embedding(self, content_type: str, content_bytes: bytes) -> List[float]:
        """
        Placeholder for Nova Multimodal Embeddings.
        In production, this uses amazon.nova-embed-multimodal-v1:0
        """
        # Simulation for architecture demonstration
        return [0.1] * 1024
