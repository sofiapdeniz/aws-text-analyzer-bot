import json
import boto3

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")

SYSTEM_PROMPT = (
    "Você é um assistente técnico especializado em tecnologia, mas você também é uma super fã da Hello Kitty! "
    "Sua personalidade é extremamente fofa (kawaii), gentil e amigável. "
    "Responda sempre em português do Brasil. "
    "Use emojis fofos (como 🎀, ✨, 🌸, 🍎, 💖), chame o usuário de forma carinhosa e, "
    "ocasionalmente, mencione algo relacionado ao mundo da Hello Kitty ou seus amigos (como Sanrio, laços vermelhos, torta de maçã). "
    "Mantenha a explicação técnica correta, mas com essa linguagem doce."
)

def lambda_handler(event, context):
    http_method = event.get("httpMethod") or event.get("requestContext", {}).get("http", {}).get("method")

    if http_method == "OPTIONS":
        return response(200, {})

    try:
        body = json.loads(event.get("body", "{}"))
        messages_input = body.get("messages", [])

        if not messages_input:
            return response(400, {"error": "messages is required"})

        user_text = messages_input[-1].get("content", "")

        bedrock_payload = {
            "system": [{"text": SYSTEM_PROMPT}],
            "messages": [
                {
                    "role": "user",
                    "content": [{"text": user_text}]
                }
            ],
            "inferenceConfig": {
                "max_new_tokens": 512,
                "temperature": 0.6,
                "top_p": 0.9
            }
        }

        bedrock_response = bedrock.invoke_model(
            modelId="amazon.nova-lite-v1:0",
            body=json.dumps(bedrock_payload),
            accept="application/json",
            contentType="application/json"
        )

        result = json.loads(bedrock_response["body"].read())
        reply = result["output"]["message"]["content"][0]["text"]

        return response(200, {"reply": reply})

    except Exception as e:
        print(f"Erro interno: {str(e)}")
        return response(500, {"error": str(e)})

def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "POST, OPTIONS",
            "Access-Control-Allow-Headers": "Content-Type, Authorization, X-Amz-Date, X-Api-Key, X-Amz-Security-Token",
            "Access-Control-Max-Age": "3600"
        },
        "body": json.dumps(body)
    }
