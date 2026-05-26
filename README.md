🧠 AI Code Explainer
Ever stared at a block of code and had absolutely no idea what it's doing? Or maybe you wrote
something that works but you're not sure why it works? This tool is built for exactly those moments.
Paste in any code, choose your experience level, and get a clear human-friendly explanation in seconds —
no textbook required.

🛠️ What's it built with?
ToolWhy we used itPythonCore programming language that powers the appStreamlitBuilds the web interface without needing any HTML or CSSGroq API (LLaMA 3.3)The AI engine that reads and explains the codepython-dotenvKeeps your API key safe and loaded from a .env file

🤔 What problem does it solve?
Learning to code is hard. Reading someone else's code is even harder. Whether you're a student
trying to understand a concept, a junior developer reviewing unfamiliar code, or a professional
who just inherited a messy codebase — understanding code quickly is a real daily challenge.
Most people either spend hours Googling line by line or give up and move on without truly
understanding what the code does. This app fixes that by acting like a patient, knowledgeable
senior developer sitting next to you, ready to explain anything instantly.
This is especially useful for:

Students learning programming for the first time who need plain-English explanations
Junior developers trying to understand open source code or team codebases
Bootcamp learners who want to go beyond just copying code and actually understand it
Experienced developers who need a quick second opinion or bug check on their code
Teachers and tutors who want to generate clear explanations for their students


🚀 How to run it
No complicated setup. Just follow these steps in order and you'll have it running in minutes.
1. Make sure Python is installed
Open your terminal (Command Prompt or PowerShell on Windows) and type:
bashpython --version
If you see something like Python 3.10.x you're good to go. If not, download it from
https://python.org/downloads and check "Add Python to PATH"
during installation.
2. Get your free Groq API key

Go to https://console.groq.com
Sign up for a free account
Go to API Keys → click Create API Key
Copy the key — it starts with gsk_...

3. Download or clone this project
If using Git:
bashgit clone https://github.com/your-username/ai-code-explainer.git
cd ai-code-explainer
Or just navigate to the project folder in your terminal:
bashcd "path\to\ai-code-explainer"
4. Install all required libraries
Run this single command:
bashpip install streamlit groq python-dotenv
5. Add your API key
Create a file called .env in the project folder and add this line:
GROQ_API_KEY=your-api-key-here
Replace your-api-key-here with the key you copied in step 2.
6. Run the app 🎉
bashstreamlit run app.py
Your browser will automatically open at http://localhost:8501 and the app will be live!

📁 Project structure
ai-code-explainer/
├── app.py              ← the main application
├── .env                ← your API key (never share or upload this)
├── .gitignore          ← tells Git to ignore the .env file
├── requirements.txt    ← list of all libraries needed
└── README.md           ← you're reading this right now

✨ Features at a glance

🔍 Step-by-step explanation in simple or advanced terms
🐛 Bug detection with fixes shown
⚡ Code improvement suggestions and best practices
💬 Rewrites your code with helpful inline comments
🌐 Supports 16 programming languages including Python, JavaScript, Java, C++, SQL and more
🌍 Output in English, Hindi, Spanish, French, or German
📊 Shows lines of code and character count
⬇️ Download the full explanation as a markdown file


❓ Common issues
ProblemFixModuleNotFoundErrorRun pip install streamlit groq python-dotenvGROQ_API_KEY is NoneMake sure .env is in the same folder as app.pyOutput is emptySelect at least one option from the sidebar before clicking ExplainApp doesn't startMake sure you cd into the project folder before runningRate limit errorGroq free tier is generous but if hit, wait a minute and try again