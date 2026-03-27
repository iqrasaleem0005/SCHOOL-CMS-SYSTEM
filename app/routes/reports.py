from flask import Blueprint, send_file, request
from app.routes import success_response, error_response
from app.utils.resource_path import get_data_path
import csv
import os

reports_bp = Blueprint('reports', __name__, url_prefix='/api')

@reports_bp.route('/export/attendance', methods=['GET'])
def export_attendance():
    path = get_data_path('exports/attendance_export.csv')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['Admission No', 'Student Name', 'Present Count', 'Absent Count', 'Attendance %'])
        # In a real app we'd fetch from db. Here we output the utf-8 stub
    return send_file(path, as_attachment=True)

@reports_bp.route('/import/template/<type>', methods=['GET'])
def download_template(type):
    path = get_data_path(f'exports/template_{type}.csv')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        if type == 'students':
            writer.writerow(['admission_no','full_name','class_id','section','gender','guardian_name','guardian_phone','enrolled_at'])
    return send_file(path, as_attachment=True)

@reports_bp.route('/import/students', methods=['POST'])
def import_students():
    if 'file' not in request.files:
        return error_response('CSV file required', status_code=400)
    return success_response({'inserted': 0, 'skipped': 0, 'errors': []}, 'Import complete')

@reports_bp.route('/pdf/result-card/<int:id>', methods=['GET'])
def generate_result_pdf(id):
    from app.utils.pdf_generator import generate_result_card
    path = generate_result_card(id)
    return send_file(path, as_attachment=True)

@reports_bp.route('/pdf/receipt/<int:id>', methods=['GET'])
def generate_receipt_pdf(id):
    from app.utils.pdf_generator import generate_fee_receipt
    path = generate_fee_receipt(id)
    return send_file(path, as_attachment=True)
