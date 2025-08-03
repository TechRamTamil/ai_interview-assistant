from flask import Flask, render_template, request
from resume_parser import extract_skills, suggest_career
from predict_score import predict_score
from mock_bot import interview_response

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    resume_text = request.form['resume']
    skills = extract_skills(resume_text)
    score = predict_score(skills)
    career = suggest_career(skills)
    return render_template('result.html', skills=skills, score=score, career=career)

@app.route('/interview', methods=['GET', 'POST'])
def interview():
    answer = ''
    if request.method == 'POST':
        question = request.form['question']
        answer = interview_response(question)
    return render_template('interview.html', answer=answer)

if __name__ == '__main__':
    app.run(debug=True)