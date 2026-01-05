# AI-Powered Code Review Assistant 🤖🧑‍💻

A Python-based static code analysis tool that reviews Python files and provides quality improvement suggestions.

## Features
- Detects bad coding practices
- Checks function complexity
- Flags poor variable naming
- Generates Markdown reports
- Web interface for practicing Python coding
- AI-powered code generation from natural language descriptions

## Tech Stack
- Python (AST module)
- Flask (for web interface)

## How to Run

### CLI Version
```bash
python main.py
```

### Web Version
```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_openai_api_key_here  # Set your OpenAI API key
python web_app.py
```
Then open http://localhost:5000 in your browser to practice Python coding with AI feedback.
