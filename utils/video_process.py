import cv2
import numpy as np
from utils.face_detect import detect_and_crop_face
from utils.forensic_checks import get_forensic_score
from utils.preprocess import preprocess_image

def process_video(video_path, model, threshold=0.5):
    '''
    Processes a video file by extracting a uniform sample of exactly 25 frames,
    running the Face Gate + Forensic + CNN pipeline on each, and averaging the results.
    
    Includes extreme memory safety constraints (frame dropping) to run securely on CPU.
    '''
    max_frames_to_sample = 25
    
    cap = cv2.VideoCapture(video_path)
    
    # Verify video opened correctly
    if not cap.isOpened():
        return 0, 0, 0, 0
        
    try:
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        # Guard: If video is exceptionally short or corrupted
        if total_frames <= 0:
            return 0, 0, 0, 0
            
        step_size = max(1, total_frames // max_frames_to_sample)
        
        accumulated_cnn = 0.0
        accumulated_forensic = 0.0
        processed_frames_count = 0
        
        for i in range(max_frames_to_sample):
            frame_id = int(min(i * step_size, total_frames - 1))
            cap.set(cv2.CAP_PROP_POS_FRAMES, frame_id)
            
            # 1. Grab frame
            ret, frame = cap.read()
            
            # Micro Fix 2: Empty Frame Protection. Corrupted/skip frames are safely ignored.
            if not ret or frame is None:
                continue
                
            # 2. Stage 1 Pipeline (Face Gate + Algorithmic Forensics)
            face_crop = detect_and_crop_face(frame)
            forensic_score = get_forensic_score(face_crop)
            
            # 3. Stage 2 Pipeline (Deep Learning CNN)
            tensor_img = preprocess_image(face_crop)
            # Expand dims to match batch format: (1, 96, 96, 3)
            tensor_batch = np.expand_dims(tensor_img, axis=0)
            
            # Predict
            cnn_pred = model.predict(tensor_batch, verbose=0)[0][0]
            
            # 4. Accumulate
            accumulated_cnn += cnn_pred
            accumulated_forensic += forensic_score
            processed_frames_count += 1
            
            # Critical Memory Fix: Delete massive uncompressed bitmap memory iteratively
            del frame
            del face_crop
            del tensor_img
            del tensor_batch
            
        # Micro Fix 3: Division Safety.
        if processed_frames_count == 0:
            # Fallback if every single frame was completely corrupt
            print("Warning: All 25 sampled frames were corrupted/empty.")
            return 0.0, 0.0, 0.0, 0
            
        avg_cnn = accumulated_cnn / processed_frames_count
        avg_forensic = accumulated_forensic / processed_frames_count
        
        # Execute Fused logic
        final_score = (avg_cnn * 0.7) + (avg_forensic * 0.3)
        
        return final_score, avg_cnn, avg_forensic, processed_frames_count

    except Exception as e:
        print(f"Error processing video {video_path}: {e}")
        return 0, 0, 0, 0
        
    finally:
        # Micro Fix 4: Always explicitly release OS file system hooks
        cap.release()
