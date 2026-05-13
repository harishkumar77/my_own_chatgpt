from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(
    base_url="https://api.tokenfactory.nebius.com/v1/",
    api_key="v1.CmQKHHN0YXRpY2tleS1lMDB6cXBxOXAyM2tqcG5ycHoSIXNlcnZpY2VhY2NvdW50LWUwMGM1enE5dzBhOTVnY2hqajIMCJv7ktAGENOeiu0BOgwImf6qmwcQgIXviQNAAloDZTAw.AAAAAAAAAAEE1vekcCX_PZZkJFktjCfI5YAPyFyZuXx1e6RyCq_4TR4_HfrtVcHOj65d6gYHUPVxfB8En2axp5tXrbBHGigI"
)

conversation = []

@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    conversation.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model="meta-llama/Meta-Llama-3.1-70B-Instruct",
        messages=conversation
    )

    ai_reply = response.choices[0].message.content

    conversation.append({
        "role": "assistant",
        "content": ai_reply
    })

    return jsonify({
        "reply": ai_reply
    })

if __name__ == "__main__":
    app.run(debug=True)
