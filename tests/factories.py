import factory
from app import db
from app.models import Student, ClassSection, Attendance, Mark, Fee, TeacherNote

class ClassFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = ClassSection
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = 'commit'
    name = factory.Sequence(lambda n: f'Class {n}')
    grade_level = factory.Sequence(lambda n: n % 12 + 1)
    academic_year = '2024-2025'

class StudentFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Student
        sqlalchemy_session = db.session
        sqlalchemy_session_persistence = 'commit'
    admission_no = factory.Sequence(lambda n: f'ADM-TEST-{n:04d}')
    full_name = factory.Faker('name')
    class_section = factory.SubFactory(ClassFactory)
    section = 'A'
    gender = 'male'
    guardian_name = factory.Faker('name')
    guardian_phone = factory.Faker('phone_number')
    status = 'active'
    enrolled_at = factory.Faker('date_this_decade')
