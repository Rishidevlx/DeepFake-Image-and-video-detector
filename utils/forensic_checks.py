import cv2
import numpy as np

def analyze_noise(image):
    '''
    Calculates the Laplacian variance of the image to detect blur/noise levels.
    GAN-generated deepfakes often have unnaturally smooth skin (low variance).
    Returns a raw variance score.
    '''
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    variance = cv2.Laplacian(gray, cv2.CV_64F).var()
    return variance

def analyze_compression(image):
    '''
    Analyzes frequency anomalies using Discrete Cosine Transforms (DCT)
    to estimate double-compression artifacts often found in deepfakes.
    Returns a raw anomaly score.
    '''
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Resize to a very small fixed 8x8 block for standard DCT behavior if needed, 
    # or apply across the whole image. Here, applying on a fixed block for stability.
    h, w = gray.shape
    # To do a reliable full-image block DCT, we'll take a central crop
    ch, cw = min(h, 64), min(w, 64)
    start_y, start_x = h//2 - ch//2, w//2 - cw//2
    roi = gray[start_y:start_y+ch, start_x:start_x+cw]
    
    if roi.size == 0 or roi.shape[0] == 0 or roi.shape[1] == 0:
        return 0.0

    # Convert to float32
    roi_float = np.float32(roi) / 255.0
    
    # Calculate DCT
    dct = cv2.dct(roi_float)
    
    # Calculate energy in high frequency components (bottom right of DCT block)
    # A simple proxy: sum of absolute values in the lower-right quadrant
    h_dct, w_dct = dct.shape
    high_freq_energy = np.sum(np.abs(dct[h_dct//2:, w_dct//2:]))
    
    return high_freq_energy

def get_forensic_score(image):
    '''
    Runs both diagnostic checks and returns a strictly clamped, normalized float 
    between 0.0 (Authentic) and 1.0 (Deepfake).
    '''
    # 1. Gather raw scores
    variance = analyze_noise(image)
    freq_energy = analyze_compression(image)
    
    # 2. Heuristics for Deepfake logic
    # - Low variance (too smooth) = Fake
    # - High high-freq energy (compression artifacts) = Fake
    
    # The thresholds here are relative and tuned for typical web media
    # Variance threshold: standard image variance is often 100-300. < 50 is suspicious.
    noise_fake_factor = max(0, 100 - variance) / 100.0  
    
    # Frequency energy threshold: standard DCT block energy might be 5-15. > 20 is suspicious.
    compression_fake_factor = freq_energy / 25.0
    
    # 3. Combine raw factors
    raw_forensic = (noise_fake_factor * 0.6) + (compression_fake_factor * 0.4)
    
    # 4. Critical Fix (Normalization) - Always clamp the output between 0 and 1
    # Example logic: score = min(max(raw_value / threshold, 0), 1)
    # Here raw_forensic is theoretically unbounded, clamp it strictly:
    score = min(max(raw_forensic, 0.0), 1.0)
    
    return score
