from app import create_app, db
from app.models import ClassSection, Subject, Teacher

def seed():
    app = create_app()
    with app.app_context():
        # Create Tables
        db.create_all()
        
        # Seed Classes
        if not ClassSection.query.first():
            db.session.add_all([
                ClassSection(name='Class 8', grade_level=8, academic_year='2024-2025'),
                ClassSection(name='Class 9', grade_level=9, academic_year='2024-2025'),
                ClassSection(name='Class 10', grade_level=10, academic_year='2024-2025')
            ])
            print("Classes seeded.")
            
        # Seed Subjects
        if not Subject.query.first():
            db.session.add_all([
                Subject(name='Mathematics', code='MATH-101'),
                Subject(name='Physics', code='PHYS-101'),
                Subject(name='Chemistry', code='CHEM-101'),
                Subject(name='English', code='ENG-101')
            ])
            print("Subjects seeded.")

        # Seed Teachers
        if not Teacher.query.first():
            db.session.add_all([
                Teacher(full_name='Mr. Tariq', employee_id='T-001', phone='0300-1112223', is_active=True),
                Teacher(full_name='Mrs. Saima', employee_id='T-002', phone='0300-4445556', is_active=True)
            ])
            print("Teachers seeded.")
            
        db.session.commit()

if __name__ == '__main__':
    seed()
