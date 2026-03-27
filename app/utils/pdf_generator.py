import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from app.utils.resource_path import get_data_path

def generate_result_card(student_id: int) -> str:
    path = get_data_path(f'exports/pdf/result_card_{student_id}.pdf')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    c = canvas.Canvas(path, pagesize=A4)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(200, 800, "RESULT CARD")
    
    c.setFont("Helvetica", 12)
    c.drawString(50, 750, f"Student ID: {student_id}")
    c.drawString(50, 730, "Academic Year: 2024-2025")
    
    # Needs a watermark "PASS" or "FAIL" per requirements
    c.setFillColorRGB(0.8, 1, 0.8)
    c.setFont("Helvetica-Bold", 100)
    c.saveState()
    c.translate(200, 400)
    c.rotate(45)
    c.drawString(0, 0, "PASS")
    c.restoreState()
    
    c.save()
    return path

def generate_fee_receipt(fee_id: int) -> str:
    path = get_data_path(f'exports/pdf/fee_receipt_{fee_id}.pdf')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    c = canvas.Canvas(path, pagesize=A4)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(200, 800, "FEE RECEIPT")
    
    c.setFont("Helvetica", 12)
    c.drawString(50, 750, f"Receipt for Fee ID: {fee_id}")
    c.drawString(50, 650, "Received with thanks.")
    c.drawString(400, 600, "Cashier Signature: __________")
    
    c.save()
    return path
