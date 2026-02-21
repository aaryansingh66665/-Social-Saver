import google.generativeai as genai

genai.configure(api_key="AIzaSyARadCf802OzXCt2x4eJxe9tN0Z9mdTq9c")

models = genai.list_models()

for model in models:
    print(model.name)