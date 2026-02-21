from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from database import save_link, get_links, search_links
from instagram import extract_instagram_data
from gemini_ai import analyze_text

from datetime import datetime

from twilio.twiml.messaging_response import MessagingResponse


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


# DASHBOARD

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):

    links = get_links()

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "links": links
    })


# SEARCH

@app.get("/search", response_class=HTMLResponse)
async def search(request: Request, query: str):

    links = search_links(query)

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "links": links
    })


# WHATSAPP WEBHOOK

@app.post("/webhook")
async def webhook(Body: str = Form(...)):

    link = Body.strip()

    print("Received:", link)

    try:

        data = extract_instagram_data(link)

        category, summary = analyze_text(data["caption"])

        save_link({

            "link": link,
            "caption": data["caption"],
            "thumbnail": data["thumbnail"],
            "category": category,
            "summary": summary,
            "date": str(datetime.now())

        })

        reply = f"✅ Saved Successfully!\nCategory: {category}"

    except Exception as e:

        print(e)

        reply = "❌ Failed to save link"


    response = MessagingResponse()

    response.message(reply)

    return Response(
        content=str(response),
        media_type="application/xml"
    )