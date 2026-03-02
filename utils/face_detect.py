import cv2
import numpy as np
import os

def detect_and_crop_face(image):
    '''
    Detects the primary face in an image using a Haar cascade and crops the image.
    If no face is detected, gracefully returns the original image.
    '''
    # Improvement 1: Face Gate. 
    # Safety Fix: Portable load path using cv2.data.haarcascades
    cascade_path = os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml")
    
    # Initialize Cascade Classifier
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    # Check if loaded correctly
    if face_cascade.empty():
        print(f"Warning: Failed to load Haar Cascade from {cascade_path}. Returning original frame.")
        return image
        
    # Convert image to grayscale for detection
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    
    # If faces found, get the largest one and crop
    if len(faces) > 0:
        # Find the largest face by area (w * h)
        largest_face = max(faces, key=lambda rect: rect[2] * rect[3])
        x, y, w, h = largest_face
        
        # Add a small padding to the crop (optional but helps CNN)
        pad_y = int(h * 0.1)
        pad_x = int(w * 0.1)
        
        y1 = max(0, y - pad_y)
        y2 = min(image.shape[0], y + h + pad_y)
        x1 = max(0, x - pad_x)
        x2 = min(image.shape[1], x + w + pad_x)
        
        cropped_face = image[y1:y2, x1:x2]
        return cropped_face
        
    # Fallback: No face found, return original image to prevent crashes
    return image
