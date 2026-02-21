# Social Saver Bot

An AI-powered web app that lets you save Instagram Reels, automatically extract captions, classify them into categories, and generate summaries using Google Gemini AI. All saved reels are organized in a dashboard with options to add and delete.

---
# demo link
https://drive.google.com/file/d/16BsdD7kWsyoI-nROvkhr3dQFuBcYkE_N/view?usp=sharing
# diagram link
https://drive.google.com/file/d/1U1m0xcVFSVaJawlYYejYLphxFiX9MGFb/view?usp=sharing
# Features

* Save Instagram Reel links
* Automatic caption extraction
* Automatic platform detection
* AI-powered category classification
* AI-generated summaries
* Prevent duplicate links
* Delete saved reels
* Dashboard interface
* MongoDB storage
* Instagram login support (to bypass scraping restrictions)

---

# AI Categories Supported

* Fitness
* Programming
* AI
* Education
* Business
* Finance
* Motivation
* Self-help
* Travel
* Food
* Fashion
* Gaming
* Technology
* Sports
* Music
* Entertainment
* Lifestyle
* Health
* Other

---

# Project Structure

```
hackethon/
│
├── main.py
├── scraper.py
├── ai.py
├── db.py
│
├── templates/
│   └── dashboard.html
│
├── venv/
│
└── README.md
```

---

# Tech Stack

* Backend: FastAPI
* Frontend: HTML, CSS, Jinja2
* Database: MongoDB
* AI: Google Gemini API
* Scraper: Instaloader
* Language: Python

---

# Installation

## 1. Clone project

```
git clone https://github.com/yourusername/social-saver-bot
cd social-saver-bot
```

---

## 2. Create virtual environment

```
python -m venv venv
```

Activate on Windows:

```
venv\Scripts\activate
```

---

## 3. Install dependencies

```
pip install fastapi uvicorn pymongo jinja2 instaloader google-genai python-multipart
```

---

## 4. Start MongoDB

Make sure MongoDB is running:

```
mongodb://localhost:27017
```

---

## 5. Add Gemini API Key

Open:

```
ai.py
```

Replace:

```
YOUR_API_KEY
```

with your Gemini key.

Get API key from:

https://aistudio.google.com/app/apikey

---

# Run Project

```
uvicorn main:app --reload
```

Open browser:

```
http://127.0.0.1:8000
```

---

# How to Use

1. Open dashboard
2. Paste Instagram Reel link
3. Click Add Reel
4. View saved reel
5. See AI summary and category

---

# Instagram Login (Required once)

To avoid scraping errors:

Login from dashboard using Instagram credentials.

Session saves automatically.

---

# Database Example

```
{
 link: "https://instagram.com/reel/abc",
 caption: "Workout reel",
 summary: "Motivational gym workout",
 category: "Fitness",
 platform: "Instagram"
}
```

---

# Test Route

```
http://127.0.0.1:8000/test
```

---

# Use Cases

* Save learning reels
* Save coding reels
* Save fitness reels
* Content organization
* Personal knowledge base

---

# Future Improvements

* WhatsApp integration
* YouTube support
* Search feature
* Category filters
* User authentication
* Cloud deployment

---

# Author

Aryan Singh

Cybersecurity Student

---

# License

Free for educational and hackathon use.
