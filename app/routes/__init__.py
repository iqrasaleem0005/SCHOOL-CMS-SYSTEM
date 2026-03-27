from flask import Blueprint

students_bp = Blueprint('students', __name__, url_prefix='/api/students')
attendance_bp = Blueprint('attendance', __name__, url_prefix='/api/attendance')
marks_bp = Blueprint('marks', __name__, url_prefix='/api/marks')
fees_bp = Blueprint('fees', __name__, url_prefix='/api/fees')
notes_bp = Blueprint('notes', __name__, url_prefix='/api/notes')
system_bp = Blueprint('system', __name__, url_prefix='/api/system')

def register_blueprints(app):
    from . import students, attendance, marks, fees, notes, system
    app.register_blueprint(students_bp)
    app.register_blueprint(attendance_bp)
    app.register_blueprint(marks_bp)
    app.register_blueprint(fees_bp)
    app.register_blueprint(notes_bp)
    app.register_blueprint(system_bp)

def success_response(data, message='Success', status_code=200):
    from flask import jsonify
    return jsonify({'success': True, 'data': data, 'message': message}), status_code

def error_response(message, errors=None, status_code=400):
    from flask import jsonify
    return jsonify({'success': False, 'data': None, 'message': message, 'errors': errors or []}), status_code
