from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import uvicorn
import os
import random

app = FastAPI()

templates = Jinja2Templates(directory="templates")


# 👉 GET (открыть страницу)
@app.get('/', response_class=HTMLResponse)
async def home(request: Request):
    nums = [random.randint(1, 9) for _ in range(3)]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "nums": nums,
        "Message": ""
    })


# 👉 POST (обработка)
@app.post('/', response_class=HTMLResponse)
async def guess(request: Request):
    form = await request.form()

    print("DEBUG:", form)  # 👈 чтобы видеть что приходит

    num1 = form.get("num1")
    num2 = form.get("num2")
    num3 = form.get("num3")

    res1 = form.get("res1")
    res2 = form.get("res2")
    res3 = form.get("res3")

    # защита от None
    if not all([num1, num2, num3, res1, res2, res3]):
        return templates.TemplateResponse("index.html", {
            "request": request,
            "nums": [1,2,3],
            "Message": "❌ Ошибка: данные не пришли"
        })

    num1, num2, num3 = int(num1), int(num2), int(num3)
    res1, res2, res3 = int(res1), int(res2), int(res3)

    if num1 == res1 and num2 == res2 and num3 == res3:
        message = "🎉 You win!"
    else:
        message = f"❌ Wrong! Было: {res1}, {res2}, {res3}"

    nums = [random.randint(1, 9) for _ in range(3)]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "nums": nums,
        "Message": message
    })


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)