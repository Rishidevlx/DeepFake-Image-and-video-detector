import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.optimizers import Adam
import cv2

def load_data_from_disk(data_dir, target_size=(96, 96)):
    '''
    Reads real and fake images from disk, processes them, and returns (X, y)
    '''
    # Verify dataset exists, otherwise create dummy tensors to allow model compilation
    if not os.path.exists(data_dir) or len(os.listdir(data_dir)) == 0:
        print(f"Dataset {data_dir} missing or empty. Using dummy data to scaffold CNN.")
        return None, None
        
    images = []
    labels = []
    
    # Real Class (Label 0)
    real_path = os.path.join(data_dir, 'real')
    if os.path.exists(real_path):
        for img_name in os.listdir(real_path):
            img = cv2.imread(os.path.join(real_path, img_name))
            if img is not None:
                img = cv2.resize(img, target_size)
                images.append(img)
                labels.append(0)
                
    # Fake Class (Label 1)
    fake_path = os.path.join(data_dir, 'fake')
    if os.path.exists(fake_path):
        for img_name in os.listdir(fake_path):
            img = cv2.imread(os.path.join(fake_path, img_name))
            if img is not None:
                img = cv2.resize(img, target_size)
                images.append(img)
                labels.append(1)
                
    if len(images) == 0:
        return None, None
        
    # Scale to 0-1
    X = np.array(images, dtype=np.float32) / 255.0
    y = np.array(labels)
    
    return X, y

def build_offline_cnn():
    '''
    Builds a lightweight Sequential Model tuned explicitly for speed over raw VRAM scaling.
    Complies with offline constraints.
    '''
    model = Sequential([
        # Shape: (96, 96, 3)
        Conv2D(32, (3, 3), activation='relu', input_shape=(96, 96, 3)),
        MaxPooling2D((2, 2)),
        
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D((2, 2)),
        
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D((2, 2)),
        
        Flatten(),
        Dense(64, activation='relu'),
        Dropout(0.5), # Prevent overfitting on small 300 img datasets
        Dense(1, activation='sigmoid') # Final prediction: 0.0 (Real) -> 1.0 (Fake)
    ])
    
    # Complies with modern TF backend optimizers
    model.compile(optimizer=Adam(learning_rate=0.001), 
                  loss='binary_crossentropy', 
                  metrics=['accuracy'])
    
    return model

if __name__ == "__main__":
    print("Initializing Deepfake Detector Offline Training Sequence...")
    
    models_dir = 'models'
    if not os.path.exists(models_dir):
        os.makedirs(models_dir)
        
    # Attempt to load actual hackathon dataset
    X, y = load_data_from_disk('dataset')
    
    model = build_offline_cnn()
    
    if X is not None and len(X) > 10:
        print(f"Loaded {len(X)} samples. Training model from scratch...")
        
        # Scikit-learn not imported at top to keep it lightweight, import locally
        from sklearn.model_selection import train_test_split
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Fast, low-memory 6-epoch cycle
        model.fit(X_train, y_train, epochs=6, batch_size=16, validation_data=(X_test, y_test))
        print("Training complete.")
    else:
        print("WARNING: 'dataset/real' and 'dataset/fake' empty or missing.")
        print("Generating a zeroed-out skeleton model so the app.py backend can boot.")
        # We don't fit, we just save the Random Initialized weights to satisfy Flask dependency
        
    # Save the architecture + weights
    model_path = os.path.join(models_dir, 'cnn_model.h5')
    model.save(model_path)
    
    print(f"Success! Model compiled strictly offline and saved to: {model_path}")
