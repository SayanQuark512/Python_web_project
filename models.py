from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class QuizResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False)
    score = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<QuizResult {self.username} - {self.score}>"
