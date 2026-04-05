from flask import Flask, request, jsonify, render_template, send_from_directory
from pipeline.input_handler import handle_input
from pipeline.model_generator import generate_3d_model
from pipeline.model_processor import process_model
from pipeline.summary_generator import generate_summary
import os, uuid
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MODEL_FOLDER'] = 'models'
os.makedirs('uploads', exist_ok=True)
os.makedirs('models', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/models/<path:filename>')
def serve_model(filename):
    return send_from_directory('models', filename)

@app.route('/generate', methods=['POST'])
def generate():
    try:
        # 1. Parse input (text / image / audio)
        description, input_type = handle_input(request)

        # 2. Generate 3D model via AI API
        raw_model_path = generate_3d_model(description)

        # 3. Process: convert to GLB, scale, centre, add material
        job_id = str(uuid.uuid4())[:8]
        glb_path = process_model(raw_model_path, job_id)

        # 4. Generate educational summary
        summary = generate_summary(description)

        return jsonify({
            'success': True,
            'model_url': f'/models/{job_id}.glb',
            'description': description,
            'summary': summary,
            'job_id': job_id
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)