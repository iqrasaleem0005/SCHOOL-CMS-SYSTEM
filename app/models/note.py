from datetime import datetime
from app import db

class TeacherNote(db.Model):
    __tablename__ = 'teacher_notes'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False, index=True)
    author_id = db.Column(db.Integer, db.ForeignKey('teachers.id'), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.id'), nullable=True)
    category = db.Column(db.String(50), nullable=False) # Behavior, Academic, Overall
    content = db.Column(db.Text, nullable=False)
    is_private = db.Column(db.Boolean, default=False) # True = only visible to teachers
    date_recorded = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'author_id': self.author_id,
            'subject_id': self.subject_id,
            'category': self.category,
            'content': self.content,
            'is_private': self.is_private,
            'date_recorded': self.date_recorded.isoformat()
        }
