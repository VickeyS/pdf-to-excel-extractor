from __future__ import annotations

import os
import re
from pathlib import Path
from typing import List, Dict

from pypdf import PdfReader
import pandas as pd


def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def parse_marksheet(text: str) -> Dict[str, object]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    def find_value(label: str) -> str:
        for line in lines:
            if line.startswith(label):
                value = line[len(label):].strip()
                if label == "Enrollment No.":
                    m = re.search(r"(\d+)", value)
                    return m.group(1) if m else value.split()[0]
                return value
        return ""

    enrollment_no = find_value("Enrollment No.")
    name = find_value("Name")

    exam_period_match = re.search(r"Exam Period\s+(.+?)\s+Semester\s+(.+?)\s+Semester", text)
    exam_period = exam_period_match.group(1).strip() if exam_period_match else ""
    semester = exam_period_match.group(2).strip() if exam_period_match else ""

    program = lines[1] if len(lines) > 1 else ""
    specialization = lines[2] if len(lines) > 2 else ""

    course_rows = []
    for line in lines:
        if line.startswith("Course Code"):
            continue
        if line.startswith("Credits Offered"):
            break
        if re.match(r"^\d{8}\s", line):
            match = re.match(r"^(\d{8})\s+(.+?)\s+([0-9.]+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)$", line)
            if match:
                course_rows.append({
                    "course_code": match.group(1),
                    "course_title": match.group(2),
                    "credit": match.group(3),
                    "cce": match.group(4),
                    "see_t": match.group(5),
                    "see_p": match.group(6),
                    "final_grade": match.group(7),
                })

    spi_match = re.search(r"SPI\s*:\s*([0-9.]+)", text)
    cgpa_match = re.search(r"CGPA\s*([0-9.]+)", text)
    class_match = re.search(r"(First Class|Higher Second Class|Second Class|Pass Class|Distinction)", text)

    return {
        "enrollment_no": enrollment_no,
        "name": name,
        "program": program,
        "specialization": specialization,
        "exam_period": exam_period,
        "semester": semester,
        "spi": spi_match.group(1) if spi_match else "",
        "cgpa": cgpa_match.group(1) if cgpa_match else "",
        "class_name": class_match.group(1).strip() if class_match else "",
        "courses": course_rows,
    }


def export_to_excel(records: List[Dict[str, object]], output_path) -> None:
    rows = []
    all_course_titles = set()
    
    # First pass: collect all unique course titles
    for record in records:
        for course in record.get('courses', []):
            course_title = course.get('course_title', '').strip()
            all_course_titles.add(course_title)
    
    all_course_titles = sorted(list(all_course_titles))
    course_keys = ['course_code', 'course_title', 'credit', 'cce', 'see_t', 'see_p', 'final_grade']
    
    # Second pass: create rows with all course columns
    for record in records:
        base = {
            "Enrollment No": record.get("enrollment_no", ""),
            "Name": record.get("name", ""),
            "Program": record.get("program", ""),
            "Specialization": record.get("specialization", ""),
            "Exam Period": record.get("exam_period", ""),
            "Semester": record.get("semester", ""),
            "SPI": record.get("spi", ""),
            "CGPA": record.get("cgpa", ""),
            "Class": record.get("class_name", ""),
        }
        
        # Create a dict of courses by title for quick lookup
        courses_by_title = {}
        for course in record.get('courses', []):
            course_title = course.get("course_title", "").strip()
            courses_by_title[course_title] = course
        
        # Add all courses in sorted order, with empty strings for missing courses
        for course_title in all_course_titles:
            if course_title in courses_by_title:
                course = courses_by_title[course_title]
                for key in course_keys:
                    base[f"{key}_{course_title}"] = course.get(key, "")
            else:
                for key in course_keys:
                    base[f"{key}_{course_title}"] = ""
        
        rows.append(base)

    df = pd.DataFrame(rows)

    # Sort by Enrollment No in ascending order
    if "Enrollment No" in df.columns:
        df = df.sort_values(by="Enrollment No", ascending=True, key=lambda x: x.astype(str).str.zfill(10)).reset_index(drop=True)

    # Handle both file paths and BytesIO objects
    if isinstance(output_path, str):
        output_path = Path(output_path)
        temp_path = output_path.with_suffix(".tmp.xlsx")
        if temp_path.exists():
            temp_path.unlink()

        try:
            df.to_excel(temp_path, index=False)
        except PermissionError:
            temp_path.unlink(missing_ok=True)
            raise

        if output_path.exists():
            try:
                output_path.unlink()
            except PermissionError:
                output_path = output_path.with_suffix(".new.xlsx")

        temp_path.replace(output_path)
    else:
        # BytesIO object
        df.to_excel(output_path, index=False)


def process_folder(input_folder: str, output_excel: str) -> None:
    pdf_files = sorted(Path(input_folder).glob("*.pdf"))
    records = []
    for pdf_file in pdf_files:
        text = extract_text_from_pdf(str(pdf_file))
        record = parse_marksheet(text)
        records.append(record)
    export_to_excel(records, output_excel)


if __name__ == "__main__":
    input_folder = "."
    output_excel = "marksheets_output.xlsx"
    process_folder(input_folder, output_excel)
    print(f"Created {output_excel}")
