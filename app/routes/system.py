from flask import request, send_file
import os
from app import db
from app.routes import system_bp, success_response, error_response
from app.utils.db_utils import create_backup, list_backups, restore_from_backup
from app.utils.resource_path import get_data_path

# Simple dynamic settings wrapper
def get_setting(key, default=None):
    from sqlalchemy import text
    try:
        res = db.session.execute(text("SELECT value FROM settings WHERE key=:k"), {'k':key}).fetchone()
        return res[0] if res else default
    except:
        return default
        
def set_setting(key, value):
    from sqlalchemy import text
    try:
        # Create table if not exists
        db.session.execute(text("CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT)"))
        db.session.execute(text("INSERT OR REPLACE INTO settings (key, value) VALUES (:k, :v)"), {'k':key, 'v':str(value)})
        db.session.commit()
    except:
        db.session.rollback()

@system_bp.route('/backup', methods=['GET'])
def manual_backup():
    try:
        path = create_backup()
        if not path:
            return error_response('Database not found - ensure app has written data first.', status_code=404)
        return send_file(path, as_attachment=True)
    except Exception as e:
        return error_response(str(e), status_code=500)

@system_bp.route('/backups', methods=['GET'])
def get_backups():
    return success_response({'items': list_backups()})

@system_bp.route('/restore', methods=['POST'])
def restore():
    try:
        if 'file' not in request.files:
            return error_response('No file provided', status_code=400)
            
        file = request.files['file']
        temp_path = get_data_path(f'backups/temp_restore_{file.filename}')
        file.save(temp_path)
        
        restore_from_backup(temp_path)
        os.remove(temp_path)
        
        return success_response(None, 'Database restored successfully')
    except Exception as e:
        return error_response(str(e), status_code=500)

@system_bp.route('/info', methods=['GET'])
def system_info():
    from app.models.student import Student
    from app.models.fee import Fee
    from app.models.attendance import Attendance
    from datetime import date
    try:
        # Failsafe if tables aren't built
        try:
            student_count = Student.query.count()
        except:
            student_count = 0
            
        # Fee stats
        total_collected = 0
        pending_dues = 0
        try:
            # Simple sum for now, can be optimized later
            all_fees = Fee.query.all()
            total_collected = sum(f.amount_paid for f in all_fees)
            pending_dues = Fee.query.filter(Fee.status != 'paid').count()
        except:
            pass

        # Today's Attendance %
        attendance_pct = "N/A"
        try:
            today = date.today()
            active_students = Student.query.filter_by(status='active').count()
            if active_students > 0:
                present_today = Attendance.query.filter_by(date=today, status='present').count()
                attendance_pct = f"{round((present_today / active_students) * 100)}%"
        except:
            pass
            
        db_path = get_data_path('database/sms.db')
        size = round(os.path.getsize(db_path) / 1024, 1) if os.path.exists(db_path) else 0
        backups = list_backups()
        last_backup = backups[0]['created_at'] if backups else None
        
        return success_response({
            'version': '1.0.0',
            'db_path': db_path,
            'db_size_kb': size,
            'last_backup': last_backup,
            'student_count': student_count,
            'total_collected': total_collected,
            'pending_dues': pending_dues,
            'attendance_today': attendance_pct
        })
    except Exception as e:
        return error_response(str(e), status_code=500)

@system_bp.route('/settings', methods=['GET'])
def get_settings():
    return success_response({
        'school_name': get_setting('school_name', 'My School'),
        'school_address': get_setting('school_address', ''),
        'school_phone': get_setting('school_phone', ''),
        'academic_year': get_setting('academic_year', '2024-2025'),
        'fee_receipt_prefix': get_setting('fee_receipt_prefix', 'SMS'),
        'auto_backup_enabled': get_setting('auto_backup_enabled', 'true') == 'true'
    })

@system_bp.route('/settings', methods=['PUT'])
def update_settings():
    data = request.json
    for k, v in data.items():
        if v is True:
            v = 'true'
        elif v is False:
            v = 'false'
        set_setting(k, str(v))
    return success_response(None, 'Settings updated')

@system_bp.route('/classes', methods=['GET'])
def get_classes():
    from app.models import ClassSection
    classes = ClassSection.query.all()
    return success_response({'items': [c.to_dict() for c in classes]})

@system_bp.route('/subjects', methods=['GET'])
def get_subjects():
    from app.models import Subject
    subjects = Subject.query.all()
    return success_response({'items': [s.to_dict() for s in subjects]})

@system_bp.route('/teachers', methods=['GET'])
def get_teachers():
    from app.models import Teacher
    teachers = Teacher.query.filter_by(is_active=True).all()
    return success_response({'items': [t.to_dict() for t in teachers]})
@system_bp.route('/classes', methods=['POST'])
def create_class():
    from app.models import ClassSection
    try:
        data = request.json
        if not data or 'name' not in data:
            return error_response('Class name is required', status_code=400)
            
        new_class = ClassSection(
            name=data['name'],
            grade_level=data.get('grade_level', 0),
            academic_year=data.get('academic_year', '2024-2025')
        )
        db.session.add(new_class)
        db.session.commit()
        return success_response(new_class.to_dict(), 'Class created successfully', 201)
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)
