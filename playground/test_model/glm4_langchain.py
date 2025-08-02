from zai import ZhipuAiClient
import os
from dotenv import load_dotenv
load_dotenv()

try:
    client = ZhipuAiClient(
        api_key=os.getenv("ZAI_PUBLIC_API_KEY"),
    )
    response = client.chat.completions.create(
        model="glm-4.5",
        messages=[
            {"role":"system","content":"你是一个大学的资深教授,特别是人工智能和AI领域,请从专业的角度解读用户的问题"},
            {"role":"user","content":"什么是人工智能,它是如何实现识别人类意图的"}
        ],
        stream=True
    )

    for chunk in response:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content,end='')
except Exception as e:
    print(e)