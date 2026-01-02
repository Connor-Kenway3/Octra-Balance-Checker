import requests
from fastapi import FastAPI, Form, Request, Response
from fastapi.templating import Jinja2Templates
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import os
import json
import httpx

app = FastAPI()
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), "..", "templates"))
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), "..", "static")), name="static")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

UPSTREAM_TIMEOUT = 10.0  # seconds



@app.get("/")
async def homepage(request: Request):
    print('rendered')
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/balance")
async def check_allocation(request: Request, address: str = Form(...)):
    print(address)
    url = f"https://octra.network/balance/{address}"
    try:
        async with httpx.AsyncClient(timeout=UPSTREAM_TIMEOUT) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            response = resp.json()
            balance = float(response.get("balance", 0))
            print(f"Allocation: {balance}")
    except Exception as e:
        balance = None
        try:
            print(resp.json())  # Only if response exists
        except:
            print("No JSON response")
        print(e)

    return JSONResponse({
        "balance": balance,
    })

