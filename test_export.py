from extract_marksheets import export_to_excel
from io import BytesIO
import pandas as pd

# Test data
records = [
    {
        'enrollment_no': '21012250210002',
        'name': 'ABBASHYDER',
        'program': 'Diploma Engineering',
        'specialization': 'COMPUTER ENGINEERING',
        'exam_period': 'Summer-2026',
        'semester': '6th',
        'spi': '6.52',
        'cgpa': '6.53',
        'class_name': 'First Class',
        'courses': [
            {'course_code': '25020601', 'course_title': 'Project II', 'credit': '4.0', 'cce': 'O', 'see_t': '-', 'see_p': 'O++', 'final_grade': 'O+'},
            {'course_code': '25020602', 'course_title': 'Mobile Computing', 'credit': '5.0', 'cce': 'E', 'see_t': 'B+', 'see_p': 'A+', 'final_grade': 'B'},
        ]
    },
    {
        'enrollment_no': '22012250210027',
        'name': 'ROHIT ANUBHAV',
        'program': 'Diploma Engineering',
        'specialization': 'COMPUTER ENGINEERING',
        'exam_period': 'Summer-2026',
        'semester': '6th',
        'spi': '6.86',
        'cgpa': '6.47',
        'class_name': 'Higher Second Class',
        'courses': [
            {'course_code': '25020601', 'course_title': 'Project II', 'credit': '4.0', 'cce': 'O++', 'see_t': '-', 'see_p': 'A', 'final_grade': 'A++'},
        ]
    }
]

output = BytesIO()
export_to_excel(records, output)
output.seek(0)

# Save to temp file to inspect
with open('test_output.xlsx', 'wb') as f:
    f.write(output.getvalue())

output.seek(0)

# Read back and check
df = pd.read_excel(output)
print("After reading from Excel:")
print(f"Shape: {df.shape}")
print(f"\nRow 2 data (ROHIT ANUBHAV):")
print(df.iloc[1][df.iloc[1] != ''].to_dict())
print(f"\nAll values in Row 2:")
for col in df.columns:
    val = df.iloc[1][col]
    print(f"  {col}: '{val}'")
