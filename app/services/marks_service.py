def calculate_grade(marks_obtained: float, total_marks: float) -> tuple[float, str]:
    """Returns (percentage, grade_letter)"""
    if total_marks == 0:
        return 0.0, 'N/A'
        
    percentage = (marks_obtained / total_marks) * 100
    
    grade = (
        'A+' if percentage >= 90 else
        'A'  if percentage >= 80 else
        'B'  if percentage >= 70 else
        'C'  if percentage >= 60 else
        'D'  if percentage >= 50 else
        'F'
    )
    return round(percentage, 2), grade
