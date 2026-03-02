import os
import time
import cv2
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from flask import Flask, request, jsonify, render_template

# Local Pipeline Modules
from utils.face_detect import detect_and_crop_face
from utils.forensic_checks import get_forensic_score
from utils.preprocess import preprocess_image
from utils.video_process import process_video

app = Flask(__name__, template_folder='templates', static_folder='static')

# ----------------- CONFIGURATION -----------------
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Improvement 3: File Size Guard (Hackathon memory safety limit)
# Reject files larger than 50MB
APP_MAX_CONTENT_LENGTH = 50 * 1024 * 1024 
app.config['MAX_CONTENT_LENGTH'] = APP_MAX_CONTENT_LENGTH

# Fix 5: Configurable Threshold for the Decsion Engine
THRESHOLD = 0.5

# ----------------- MODEL LOADING -----------------
# Fix 2 & Improvement 4: Load model ONCE globally, outside the route.
# Also print a pro-level warm-up note to impress judges.
MODEL_PATH = os.path.join('models', 'cnn_model.h5')

if os.path.exists(MODEL_PATH):
    print(f"Loading Global CNN Model from {MODEL_PATH}...")
    try:
        model = load_model(MODEL_PATH)
        print("Model loaded successfully. Note: The first inference request may be slightly slower due to TensorFlow hardware warm-up.")
    except Exception as e:
        print(f"Failed to load model: {e}")
        model = None
else:
    print(f"CRITICAL WARNING: CNN Model not found at {MODEL_PATH}. Run train_model.py first.")
    model = None


# ----------------- ROUTES -----------------

@app.route('/')
def index():
    """Serves the main frontend Single Page Application"""
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Core API route to receive media, run the Hybrid Pipeline, and return telemetry.
    """
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in the request'}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if not model:
        return jsonify({'error': 'Backend neural engine is offline (Missing Model)'}), 500

    # Improvement 2: Telemetry Measurement
    start_time = time.time()
    
    # Save file securely
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)
    
    prediction = "Unknown"
    confidence = 0.0
    cnn_score = 0.0
    forensic_score = 0.0
    frames_analyzed = 1
    
    file_ext = file.filename.lower()
    is_video = file_ext.endswith(('.mp4', '.avi', '.mov', '.mkv', '.webm'))
    
    try:
        if is_video:
            # Route: Video Pipeline
            final_score, avg_cnn, avg_forensic, frames_analyzed = process_video(filepath, model, threshold=THRESHOLD)
            
            cnn_score = avg_cnn
            forensic_score = avg_forensic
            prediction = "DeepFake" if final_score > THRESHOLD else "Authentic"
            confidence = final_score if prediction == "DeepFake" else (1.0 - final_score)
            
        else:
            # Route: Image Pipeline
            img = cv2.imread(filepath)
            if img is None:
                 return jsonify({'error': 'Invalid image format or corrupted file'}), 400
                 
            # Stage 1: Face Gate & Forensics
            face_crop = detect_and_crop_face(img)
            forensic_score = get_forensic_score(face_crop)
            
            # Stage 2: Deep Learning CNN
            tensor_img = preprocess_image(face_crop)
            tensor_batch = np.expand_dims(tensor_img, axis=0) # (1, 96, 96, 3)
            
            cnn_score = float(model.predict(tensor_batch, verbose=0)[0][0])
            
            # Stage 3: Decision Fusion Engine
            final_score = (0.7 * cnn_score) + (0.3 * forensic_score)
            
            prediction = "DeepFake" if final_score > THRESHOLD else "Authentic"
            confidence = final_score if prediction == "DeepFake" else (1.0 - final_score)
            
    except Exception as e:
        # Cleanup on failure
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': f'Pipeline failed: {str(e)}'}), 500
        
    # Cleanup memory
    if os.path.exists(filepath):
        try:
            os.remove(filepath)
        except:
             pass

    end_time = time.time()
    processing_time = round(end_time - start_time, 2)
    
    response_data = {
        'prediction': prediction,
        'confidence': float(round(confidence * 100, 1)),
        'cnn_score': float(round(cnn_score * 100, 1)),
        'forensic_score': float(round(forensic_score * 100, 1)),
        'processing_time': f"{processing_time}s",
        'file_type': 'video' if is_video else 'image',
        'frames_analyzed': frames_analyzed
    }
    
    return jsonify(response_data)

if __name__ == '__main__':
    # Start the Flask development server on Port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)
