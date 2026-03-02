import cv2
import numpy as np

def preprocess_image(image, input_shape=(96, 96)):
    '''
    Standardizes image inference size and normalizes pixel values
    to be consumed by the Custom CNN.
    '''
    # Basic Resize constraint
    resized_image = cv2.resize(image, input_shape)
    
    # Normalize pixel values
    normalized_image = np.float32(resized_image) / 255.0
    
    # Ensure it's in the correct shape (96, 96, 3) 
    return normalized_image
