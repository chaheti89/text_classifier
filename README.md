Installation & Setup
1 — Clone the repository:
git clone https://github.com/chaheti89/text_classifier.gitgit clone https://github.com/chaheti89/text_classifier.git
cd text_classifier
2 — Create a virtual environment:
bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

3 — Install dependencies:
bashpip install -r requirements.txt
4 — Start the server:
bashpython -m uvicorn main:app --reload
```

#5 — Server is running at:
```
http://127.0.0.1:8000
```

# Testing the API

#Option 1 — Swagger UI (easiest):**

Open your browser and go to:
```
http://127.0.0.1:8000/docs
Click POST /analyze, enter your text in the string , Execute
