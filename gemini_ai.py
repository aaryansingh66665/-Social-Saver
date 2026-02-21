import google.generativeai as genai

genai.configure(api_key="AIzaSyARadCf802OzXCt2x4eJxe9tN0Z9mdTq9c")

model = genai.GenerativeModel("gemini-2.5-flash")


def analyze_text(text):

    prompt = f"""
Categorize this Instagram content into one word category:

{text}

Reply format:

Category: Fitness
Summary: Workout video
"""

    response = model.generate_content(prompt)

    result = response.text

    category = "Other"
    summary = text

    for line in result.split("\n"):

        if "Category:" in line:

            category = line.split(":")[1].strip()

        if "Summary:" in line:

            summary = line.split(":")[1].strip()

    return category, summary