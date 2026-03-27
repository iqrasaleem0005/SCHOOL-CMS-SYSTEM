from datetime import datetime
from app import db

class Fee(db.Model):
    __tablename__ = 'fees'
    
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False, index=True)
    fee_type = db.Column(db.String(50), nullable=False)
    amount_due = db.Column(db.Float, nullable=False)
    amount_paid = db.Column(db.Float, nullable=False, default=0.0)
    due_date = db.Column(db.Date, nullable=False)
    payment_method = db.Column(db.String(50), nullable=True) # Cash, Bank, Online
    receipt_no = db.Column(db.String(50), unique=True, nullable=True, index=True)
    status = db.Column(db.String(20), nullable=False, default='unpaid') # paid, unpaid, overdue
    notes = db.Column(db.Text, nullable=True)
    paid_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'fee_type': self.fee_type,
            'amount_due': self.amount_due,
            'amount_paid': self.amount_paid,
            'balance': self.amount_due - self.amount_paid,
            'due_date': self.due_date.isoformat(),
            'payment_method': self.payment_method,
            'receipt_no': self.receipt_no,
            'status': self.status,
            'notes': self.notes,
            'paid_at': self.paid_at.isoformat() if self.paid_at else None
        }
