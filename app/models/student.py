from datetime import datetime
from app import db

class Student(db.Model):
    __tablename__ = 'students'

    id = db.Column(db.Integer, primary_key=True)
    admission_no = db.Column(db.String(20), unique=True, nullable=False, index=True)
    full_name = db.Column(db.String(100), nullable=False)
    class_id = db.Column(db.Integer, db.ForeignKey('classes.id'), nullable=False, index=True)
    section = db.Column(db.String(10), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=True)
    guardian_name = db.Column(db.String(100), nullable=False)
    guardian_phone = db.Column(db.String(20), nullable=False)
    guardian_email = db.Column(db.String(100), nullable=True)
    address = db.Column(db.Text, nullable=True)
    photo_filename = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(20), default='active', nullable=False)
    enrolled_at = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    attendances = db.relationship('Attendance', backref='student', lazy='dynamic')
    marks = db.relationship('Mark', backref='student', lazy='dynamic')
    fees = db.relationship('Fee', backref='student', lazy='dynamic')
    notes = db.relationship('TeacherNote', backref='student', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'admission_no': self.admission_no,
            'full_name': self.full_name,
            'class_id': self.class_id,
            'section': self.section,
            'gender': self.gender,
            'date_of_birth': self.date_of_birth.isoformat() if self.date_of_birth else None,
            'guardian_name': self.guardian_name,
            'guardian_phone': self.guardian_phone,
            'guardian_email': self.guardian_email,
            'address': self.address,
            'photo_filename': self.photo_filename,
            'status': self.status,
            'enrolled_at': self.enrolled_at.isoformat() if self.enrolled_at else None
        }
