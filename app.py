from flask import Flask, render_template, send_file, abort
import os

app = Flask(__name__)

# Define resume filename
RESUME_FILENAME = 'Rubiales_CarlJohn_RESUME.pdf'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/resume')
def view_resume():
    """View resume in browser"""
    resume_path = os.path.join(app.root_path, 'static', RESUME_FILENAME)
    
    # Debug: Print the path being checked
    print(f"Looking for resume at: {resume_path}")
    print(f"File exists: {os.path.exists(resume_path)}")
    
    if os.path.exists(resume_path):
        return send_file(resume_path, mimetype='application/pdf')
    else:
        # List files in static directory for debugging
        static_dir = os.path.join(app.root_path, 'static')
        if os.path.exists(static_dir):
            files = os.listdir(static_dir)
            print(f"Files in static directory: {files}")
        abort(404, description=f"Resume not found at {resume_path}")

@app.route('/download-resume')
def download_resume():
    """Download resume as attachment"""
    resume_path = os.path.join(app.root_path, 'static', RESUME_FILENAME)
    
    if os.path.exists(resume_path):
        return send_file(
            resume_path,
            mimetype='application/pdf',
            as_attachment=True,
            download_name='Carl_John_Rubiales_RESUME.pdf'
        )
    else:
        abort(404, description=f"Resume not found at {resume_path}")

if __name__ == '__main__':
    # Print startup info
    print(f"App root path: {app.root_path}")
    print(f"Looking for resume: {RESUME_FILENAME}")
    app.run(debug=True)