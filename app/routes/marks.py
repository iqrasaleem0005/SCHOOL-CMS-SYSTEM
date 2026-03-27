from flask import request
from app import db
from app.models import Mark, Student
from app.routes import marks_bp, success_response, error_response

@marks_bp.route('/', methods=['GET'])
def get_marks():
    try:
        class_id = request.args.get('class_id')
        subject_id = request.args.get('subject_id')
        exam_type = request.args.get('exam_type')
        
        query = Mark.query.join(Student)
        if class_id:
            query = query.filter(Student.class_id == class_id)
        if subject_id:
            query = query.filter(Mark.subject_id == subject_id)
        if exam_type:
            query = query.filter(Mark.exam_type == exam_type)
            
        marks = query.all()
        return success_response({'items': [m.to_dict() for m in marks]})
    except Exception as e:
        return error_response(str(e), status_code=500)

@marks_bp.route('/bulk', methods=['POST'])
def bulk_marks():
    try:
        data = request.json
        if not data or 'records' not in data:
            return error_response('records are required', status_code=400)
            
        for r_data in data['records']:
            student_id = r_data['student_id']
            subject_id = r_data['subject_id']
            exam_type = r_data['exam_type']
            
            existing = Mark.query.filter_by(
                student_id=student_id, 
                subject_id=subject_id, 
                exam_type=exam_type
            ).first()
            
            if existing:
                existing.obtained_marks = r_data['obtained_marks']
                existing.total_marks = r_data['total_marks']
                existing.percentage = r_data.get('percentage', 0.0)
                existing.grade = r_data.get('grade', 'N/A')
                existing.remarks = r_data.get('remarks')
            else:
                new_mark = Mark(**r_data)
                db.session.add(new_mark)
                
        db.session.commit()
        return success_response(None, 'Marks saved successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)
