from marshmallow import Schema, fields, validate, ValidationError

class StudentSchema(Schema):
    admission_no = fields.String(required=True, validate=validate.Length(min=1, max=20))
    full_name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    class_id = fields.Integer(required=True)
    section = fields.String(required=True, validate=validate.Length(1))
    gender = fields.String(required=True, validate=validate.OneOf(['male', 'female', 'other']))
    date_of_birth = fields.Date(allow_none=True)
    guardian_name = fields.String(required=True)
    guardian_phone = fields.String(required=True)
    guardian_email = fields.Email(allow_none=True)
    address = fields.String(allow_none=True)
