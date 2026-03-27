from app import db

class Teacher(db.Model):
    __tablename__ = 'teachers'
    
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    employee_id = db.Column(db.String(50), nullable=False, unique=True, index=True)
    phone = db.Column(db.String(20), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    
    notes = db.relationship('TeacherNote', backref='author', lazy='dynamic')
    
    def to_dict(self):
        return {
            'id': self.id,
            'full_name': self.full_name,
            'employee_id': self.employee_id,
            'phone': self.phone,
            'is_active': self.is_active
        }
