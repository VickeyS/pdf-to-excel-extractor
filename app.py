from flask import Flask, request, send_file, jsonify, session
from flask_cors import CORS
import os
import sys
from pathlib import Path
from io import BytesIO
import tempfile
import traceback
import json

from extract_marksheets import extract_text_from_pdf, parse_marksheet, export_to_excel

app = Flask(__name__)
CORS(app)
app.secret_key = 'pdf-extractor-secret-key'

# In-memory storage for extracted data
extracted_data = {}

@app.route('/')
def index():
    return send_file(os.path.join(os.path.dirname(__file__), 'index.html'))

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'PDF to Excel Extractor'}), 200

@app.route('/api/preview', methods=['POST'])
def preview():
    """Extract data and return as JSON for preview"""
    try:
        if 'files' not in request.files:
            return jsonify({'error': 'No files provided'}), 400

        files = request.files.getlist('files')
        if len(files) == 0:
            return jsonify({'error': 'No PDF files selected'}), 400

        records = []
        errors = []
        session_id = request.form.get('session_id', 'default')

        for file in files:
            if not file.filename.lower().endswith('.pdf'):
                errors.append(f"{file.filename}: Not a PDF file")
                continue

            try:
                pdf_bytes = file.read()
                if len(pdf_bytes) == 0:
                    errors.append(f"{file.filename}: Empty file")
                    continue

                temp_dir = tempfile.gettempdir()
                temp_file = os.path.join(temp_dir, file.filename)
                with open(temp_file, 'wb') as f:
                    f.write(pdf_bytes)

                text = extract_text_from_pdf(temp_file)
                record = parse_marksheet(text)
                records.append(record)

                os.remove(temp_file)
            except Exception as e:
                errors.append(f"{file.filename}: {str(e)}")

        if len(records) == 0:
            return jsonify({
                'error': 'No valid records extracted',
                'details': errors
            }), 400

        # Store data in session for later export
        extracted_data[session_id] = records

        # Convert records to JSON-serializable format for preview
        preview_records = []
        for record in records:
            preview_record = {
                'enrollment_no': record.get('enrollment_no', ''),
                'name': record.get('name', ''),
                'program': record.get('program', ''),
                'specialization': record.get('specialization', ''),
                'exam_period': record.get('exam_period', ''),
                'semester': record.get('semester', ''),
                'spi': record.get('spi', ''),
                'cgpa': record.get('cgpa', ''),
                'class_name': record.get('class_name', ''),
                'course_count': len(record.get('courses', []))
            }
            preview_records.append(preview_record)

        return jsonify({
            'success': True,
            'session_id': session_id,
            'records': preview_records,
            'total_records': len(records),
            'errors': errors if errors else None
        }), 200

    except Exception as e:
        traceback.print_exc()
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500

@app.route('/api/export', methods=['POST'])
def export():
    """Export previewed data to Excel"""
    try:
        session_id = request.json.get('session_id', 'default')

        if session_id not in extracted_data:
            return jsonify({'error': 'No data found. Please preview files first.'}), 400

        records = extracted_data[session_id]

        output_bytes = BytesIO()
        export_to_excel(records, output_bytes)
        output_bytes.seek(0)

        # Clear session data after export
        del extracted_data[session_id]

        return send_file(
            output_bytes,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=f'marksheets_{session_id}.xlsx'
        ), 200

    except Exception as e:
        traceback.print_exc()
        return jsonify({
            'error': 'Export failed',
            'message': str(e)
        }), 500

@app.route('/api/info', methods=['GET'])
def info():
    return jsonify({
        'name': 'PDF to Excel Extractor',
        'version': '1.0.0',
        'description': 'Extracts marksheet data from PDFs and exports to Excel',
        'supported_formats': ['PDF'],
        'output_format': 'XLSX'
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
