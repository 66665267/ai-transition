from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()
API_KEY = "e5abc6a37ff2464b6612783cfe072b95.HQGdHAC9Klj0cQsn"

chat_memory = [{"role": "system", "content": "你是一个聪明的助手。"}]


class ChatRequest(BaseModel):
    question: str


@app.post("/chat")
def chat_with_memory(req: ChatRequest):
    global chat_memory
    chat_memory.append({"role": "user", "content": req.question})
    if len(chat_memory) > 7:
        chat_memory = chat_memory[-7:]

    # ==========================================
    # 👇 从这里开始，给程序穿上防弹衣
    # ==========================================

    try:  # 👈 填空 1：尝试执行以下代码 (提示：try)
        url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        }
        data = {"model": "glm-4-flash", "messages": chat_memory}

        response = requests.post(url, headers=headers, json=data)

        # 如果大模型报错（比如Key不对、断网），代码会在这里抛出异常
        result = response.json()
        ai_reply = result["choices"][0]["message"]["content"]

        chat_memory.append({"role": "assistant", "content": ai_reply})
        return {"answer": ai_reply, "记忆条数": len(chat_memory)}

    except Exception as e:  # 👈 填空 2：如果发生任何错误，捕获它 (提示：except)
        # 遇到错误时，把错误打印在后台，方便自己排查
        print(f"报错了：{e}")
        # 给前端返回一句温柔的提示，别让网页崩溃
        return {"status": "error", "msg": "AI 大脑正在维护中，请稍后再试！"}
