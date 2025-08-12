from fastapi import FastAPI, Request
from twilio.twiml.messaging_response import MessagingResponse
from telegram import Bot
import os
from dotenv import load_dotenv
from agent import agent

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = Bot(token=TELEGRAM_TOKEN)

app = FastAPI()

@app.post("/whatsapp")
async def whatsapp_webhook(request: Request):
    data = await request.form()
    msg = data.get("Body", "")
    answer = agent.run(msg)
    resp = MessagingResponse()
    resp.message(answer)
    return str(resp)

@app.post("/telegram")
async def telegram_webhook(request: Request):
    data = await request.json()
    chat_id = data["message"]["chat"]["id"]
    message = data["message"]["text"]
    answer = agent.run(message)
    bot.send_message(chat_id=chat_id, text=answer)
    return {"ok": True}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
