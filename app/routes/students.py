from flask import request
from app import db
from app.models import Student
from app.routes import students_bp, success_response, error_response
from sqlalchemy.exc import IntegrityError

@students_bp.route('/', methods=['GET'])
def get_students():
    try:
        class_id = request.args.get('class_id')
        status = request.args.get('status', 'active')
        query = Student.query.filter_by(status=status)
        if class_id:
            query = query.filter_by(class_id=class_id)
        
        students = query.all()
        return success_response({'items': [s.to_dict() for s in students]})
    except Exception as e:
        return error_response(str(e), status_code=500)

@students_bp.route('/<int:id>', methods=['GET'])
def get_student(id):
    try:
        student = Student.query.get_or_404(id)
        return success_response(student.to_dict())
    except Exception as e:
        return error_response(str(e), status_code=500)

@students_bp.route('/', methods=['POST'])
def create_student():
    from app.schemas import StudentSchema
    from marshmallow import ValidationError
    from datetime import date
    try:
        data = request.json
        if not data:
            return error_response('No data provided', status_code=400)
            
        validated_data = StudentSchema().load(data)
        
        # Bug Fix: Handle missing required database field 'enrolled_at'
        if 'enrolled_at' not in validated_data:
            validated_data['enrolled_at'] = date.today()
            
        student = Student(**validated_data)
        db.session.add(student)
        db.session.commit()
        return success_response(student.to_dict(), 'Student created successfully', 201)
    except ValidationError as err:
        return error_response('Validation failed', errors=err.messages, status_code=400)
    except IntegrityError as ie:
        db.session.rollback()
        # Distinguish unique constraint vs others
        msg = str(ie.orig)
        if 'UNIQUE constraint failed: students.admission_no' in msg:
            return error_response('Admission number already exists', status_code=409)
        return error_response(f'Database integrity error: {msg}', status_code=500)
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)

@students_bp.route('/<int:id>', methods=['PUT'])
def update_student(id):
    try:
        student = Student.query.get_or_404(id)
        data = request.json
        for key, value in data.items():
            if hasattr(student, key):
                setattr(student, key, value)
        db.session.commit()
        return success_response(student.to_dict(), 'Student updated successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)

@students_bp.route('/<int:id>', methods=['DELETE'])
def delete_student(id):
    try:
        if not request.args.get('confirm') == 'yes':
            return error_response('Confirmation required', status_code=400)
            
        student = Student.query.get_or_404(id)
        student.status = 'inactive'
        db.session.commit()
        return success_response(None, 'Student deleted successfully')
    except Exception as e:
        db.session.rollback()
        return error_response(str(e), status_code=500)

@students_bp.route('/<int:id>/photo', methods=['POST'])
def upload_photo(id):
    from PIL import Image
    from app.utils.resource_path import get_data_path
    import imghdr
    import os

    try:
        if 'file' not in request.files:
            return error_response('No file uploaded', status_code=400)
            
        file = request.files['file']
        
        # Server-side MIME validation
        file_header = file.read(32)
        file.seek(0)
        file_type = imghdr.what(None, file_header)
        if file_type not in ('jpeg', 'png'):
            return error_response('Only JPEG and PNG images are allowed.', status_code=400)
            
        student = Student.query.get_or_404(id)
        
        # Resize with letterbox padding
        img = Image.open(file).convert('RGB')
        PHOTO_SIZE = (300, 300)
        img.thumbnail(PHOTO_SIZE, Image.Resampling.LANCZOS)
        background = Image.new('RGB', PHOTO_SIZE, (255, 255, 255))
        offset = ((PHOTO_SIZE[0] - img.width) // 2, (PHOTO_SIZE[1] - img.height) // 2)
        background.paste(img, offset)
        
        filename = f'{id}.jpg'
        photo_dir = get_data_path('photos/')
        os.makedirs(photo_dir, exist_ok=True)
        photo_path = os.path.join(photo_dir, filename)
        background.save(photo_path, 'JPEG', quality=85)
        
        student.photo_filename = filename
        db.session.commit()
        
        return success_response({'filename': filename}, 'Photo uploaded')
    except Exception as e:
        return error_response(str(e), status_code=500)
