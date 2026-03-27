from flask import request
from app import db
from app.models import Fee
from app.routes import fees_bp, success_response, error_response
from datetime import datetime
from app.services.fee_service import generate_receipt_no

@fees_bp.route('/student/<int:id>', methods=['GET'])
def get_student_fees(id):
    try:
        fees = Fee.query.filter_by(student_id=id).all()
        return success_response({'items': [f.to_dict() for f in fees]})
    except Exception as e:
        return error_response(str(e), status_code=500)

@fees_bp.route('/', methods=['POST'])
def create_fee():
    try:
        data = request.json
        if not data:
            return error_response('Data is required', status_code=400)
            
        # Check and cast due_date if string
        if 'due_date' in data and isinstance(data['due_date'], str):
            data['due_date'] = datetime.strptime(data['due_date'], '%Y-%m-%d').date()
            
        fee = Fee(**data)
        db.session.add(fee)
        
        # Flush to get ID, but keep transaction open
        db.session.flush()
        
        # Generate thread-safe receipt number
        fee.receipt_no = generate_receipt_no(fee.id)
        
        db.session.commit()
        return success_response(fee.to_dict(), 'Fee record created', 201)
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)
