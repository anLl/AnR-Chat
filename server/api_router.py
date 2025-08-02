from typing import Union, Optional
from pydantic import BaseModel

from fastapi import FastAPI, Body
import uvicorn
from server.chat.chat import chat

app = FastAPI(description="AnR-CHAT server")

# class ChatRequest(BaseModel):
#     query: str = ""
#     model_name: str = "glm-4.5"
#     temperature: float = 0.8
#     max_tokens: Optional[int] = None

# @app.post("/api/chat", tags=["Chat"], summary="大模型对话接口")
# def server_chat(chat_request: ChatRequest):
#     return chat(query=chat_request.query,
#      model_name=chat_request.model_name, 
#      temperature=chat_request.temperature, 
#      max_tokens=chat_request.max_tokens)

app.post("/api/chat",
         tags=["Chat"],
         summary="大模型对话交互接口",
         )(chat)


if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)
