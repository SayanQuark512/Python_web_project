from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

# Folder and file where quiz results are stored
SAVE_FOLDER = "quiz_results_storage"
os.makedirs(SAVE_FOLDER, exist_ok=True)

RESULT_FILE = os.path.join(SAVE_FOLDER, "results.txt")


# Home Page
@app.route('/')
def index():
    return render_template('index.html')


# Quiz Page with Subject
@app.route('/quiz/<subject>', methods=['GET', 'POST'])
def quiz(subject):

    questions = {}

    answers = {}

    # Physics Questions
    if subject == "physics":

        questions = {
            "q1": "SI unit of Force?",
            "q2": "Speed of light is?"
        }

        answers = {
            "q1": "newton",
            "q2": "3x10^8"
        }

    # Mathematics Questions
    elif subject == "math":

        questions = {
            "q1": "2 + 2 = ?",
            "q2": "Value of Pi?"
        }

        answers = {
            "q1": "4",
            "q2": "3.14"
        }

    # Programming Questions
    elif subject == "programming":

        questions = {
            "q1": "Python is a ?",
            "q2": "HTML stands for?"
        }

        answers = {
            "q1": "language",
            "q2": "hypertext markup language"
        }

    # GK Questions
    elif subject == "gk":

        questions = {
            "q1": "Capital of India?",
            "q2": "National Animal of India?"
        }

        answers = {
            "q1": "delhi",
            "q2": "tiger"
        }

    # Submit Quiz
    if request.method == 'POST':

        username = request.form['username']

        user_q1 = request.form.get('q1', '').lower()
        user_q2 = request.form.get('q2', '').lower()

        score = 0

        if user_q1 == answers["q1"]:
            score += 1

        if user_q2 == answers["q2"]:
            score += 1

        # Save result
        with open(RESULT_FILE, 'a') as f:
            f.write(f"{username},{subject},{score}\n")

        return redirect(
            url_for(
                'results',
                username=username,
                subject=subject,
                score=score
            )
        )

    return render_template(
        'quiz.html',
        subject=subject,
        questions=questions
    )


# Results Page
@app.route('/results/<username>/<subject>/<score>')
def results(username, subject, score):

    result = {
        'username': username,
        'subject': subject,
        'score': score
    }

    return render_template(
        'quiz_results.html',
        result=result
    )


if __name__ == '__main__':
    app.run(debug=True)