from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()
API_KEY = "e5abc6a37ff2464b6612783cfe072b95.HQGdHAC9Klj0cQsn"
chat_memory = [
    {"role": "system", "content": "你是一个聪明的助手，请记住我们所有的对话。"}
]


class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat_with_memory(req: ChatRequest):
    global chat_memory
    chat_memory.append({"role": "user", "content": req.question})
    if len(chat_memory) > 7:
        chat_memory = chat_memory[-7:]

    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    data = {"model": "glm-4-flash", "messages": chat_memory}
    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    ai_reply = result["choices"][0]["message"]["content"]
    chat_memory.append({"role": "assistant", "content": ai_reply})
    return {"answer": ai_reply, "记忆条数": len(chat_memory)}
