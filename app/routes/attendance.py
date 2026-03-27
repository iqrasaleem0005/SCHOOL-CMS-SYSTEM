from flask import request
from app import db
from app.models import Attendance, Student
from app.routes import attendance_bp, success_response, error_response
from datetime import datetime

@attendance_bp.route('/', methods=['GET'])
def get_attendance():
    try:
        class_id = request.args.get('class_id')
        date_str = request.args.get('date')
        if not class_id or not date_str:
            return error_response('class_id and date are required parameters', status_code=400)
            
        date_obj = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        # Get students in class along with their attendance for this date
        students = Student.query.filter_by(class_id=class_id, status='active').all()
        records = Attendance.query.join(Student).filter(
            Student.class_id == class_id, 
            Attendance.date == date_obj
        ).all()
        
        record_map = {r.student_id: r.status for r in records}
        
        data = []
        for s in students:
            data.append({
                'student_id': s.id,
                'admission_no': s.admission_no,
                'full_name': s.full_name,
                'status': record_map.get(s.id, None)
            })
            
        return success_response({'items': data, 'date': date_str})
    except Exception as e:
        return error_response(str(e), status_code=500)

@attendance_bp.route('/bulk', methods=['POST'])
def bulk_attendance():
    try:
        data = request.json
        if not data or 'records' not in data or 'date' not in data:
            return error_response('records and date are required', status_code=400)
            
        date_obj = datetime.strptime(data['date'], '%Y-%m-%d').date()
        
        # Upsert records
        for record_data in data['records']:
            student_id = record_data['student_id']
            status = record_data['status']
            
            existing = Attendance.query.filter_by(student_id=student_id, date=date_obj).first()
            if existing:
                existing.status = status
            else:
                new_record = Attendance(student_id=student_id, date=date_obj, status=status)
                db.session.add(new_record)
                
        db.session.commit()
        return success_response(None, 'Attendance saved successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)
