from app import db

class ClassSection(db.Model):
    __tablename__ = 'classes'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    grade_level = db.Column(db.Integer, nullable=False)
    academic_year = db.Column(db.String(20), nullable=False)
    
    students = db.relationship('Student', backref='class_section', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'grade_level': self.grade_level,
            'academic_year': self.academic_year
        }
