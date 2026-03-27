from flask import request
from app import db
from app.models import TeacherNote
from app.routes import notes_bp, success_response, error_response
from datetime import datetime

@notes_bp.route('/', methods=['GET'])
def get_notes():
    try:
        student_id = request.args.get('student_id')
        is_private = request.args.get('is_private')
        
        query = TeacherNote.query
        if student_id:
            query = query.filter_by(student_id=student_id)
            
        if is_private is not None:
            is_priv_bool = str(is_private).lower() == 'true'
            query = query.filter_by(is_private=is_priv_bool)
            
        notes = query.all()
        return success_response({'items': [n.to_dict() for n in notes]})
    except Exception as e:
        return error_response(str(e), status_code=500)

@notes_bp.route('/', methods=['POST'])
def create_note():
    try:
        data = request.json
        if not data:
            return error_response('Data is required', status_code=400)
            
        if 'date_recorded' in data and isinstance(data['date_recorded'], str):
            data['date_recorded'] = datetime.strptime(data['date_recorded'], '%Y-%m-%d').date()
            
        note = TeacherNote(**data)
        db.session.add(note)
        db.session.commit()
        return success_response(note.to_dict(), 'Note created', 201)
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)

@notes_bp.route('/<int:id>', methods=['DELETE'])
def delete_note(id):
    try:
        if request.args.get('confirm') != 'yes':
            return error_response('Confirmation required', status_code=400)
            
        note = TeacherNote.query.get_or_404(id)
        db.session.delete(note)
        db.session.commit()
        return success_response(None, 'Note deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)
