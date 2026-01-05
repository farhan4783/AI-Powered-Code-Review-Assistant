from flask import Flask, render_template, request
from dotenv import load_dotenv
from src.analyzer import analyze_code_string
from src.reporter import generate_report_string
from src.ai_assistant import generate_code

load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    code = request.form['code']
    try:
        issues, tree = analyze_code_string(code)
        report = generate_report_string(issues, tree)
        return render_template('index.html', report=report, code=code)
    except SyntaxError as e:
        return render_template('index.html', error=f"Syntax Error: {e}", code=code)

@app.route('/generate', methods=['POST'])
def generate():
    description = request.form['description']
    generated_code = generate_code(description)
    return render_template('index.html', generated_code=generated_code, description=description)

if __name__ == '__main__':
    app.run(debug=True)
