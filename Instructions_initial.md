# 🛡️ Hybrid DeepFake Image & Video Detector (Fully Offline, From Scratch)

## 📌 Project Objective

Build a lightweight, fully offline DeepFake detection web application that analyzes uploaded **images and videos** and classifies them as **Authentic** or **DeepFake** with a confidence score.

The system uses a **Hybrid Detection Pipeline**:

* ⚡ Fast forensic analysis (rule-based)
* 🤖 Lightweight CNN trained from scratch
* 🧠 Decision fusion for improved robustness

---

## 🚫 Strict Constraints

The system MUST NOT use:

* ❌ Any LLM
* ❌ Any external API
* ❌ Any pretrained deep learning weights
* ❌ Any cloud inference
* ❌ Heavy GPU dependency

The system MUST:

* ✅ Run fully offline
* ✅ Train from scratch locally
* ✅ Work on CPU-only machines (i3 compatible)
* ✅ Provide explainable output

---

# 🧠 High-Level Architecture

```
Frontend (HTML/CSS/JS)
        ↓
Flask Backend (Python)
        ↓
Media Processing (OpenCV)
        ↓
Stage 1: Forensic Analysis ⚡
        ↓
Stage 2: Lightweight CNN 🤖
        ↓
Decision Fusion Engine
        ↓
Result returned to Frontend
```

---

# 🎯 Core Features

## Functional Requirements

* Upload image or video
* Automatic file type detection
* Face-based deepfake analysis
* Hybrid detection pipeline
* Confidence score output
* Video frame sampling + aggregation
* Clean responsive UI
* Fully offline processing

---

## Performance Targets

* CPU-only execution
* Works on low RAM systems
* Handles short videos efficiently
* Fast inference for demo
* Lightweight training time

---

# 🖥️ Frontend Plan

## Technologies

* HTML5
* CSS3
* Vanilla JavaScript
* Optional: Bootstrap or Tailwind CDN

---

## UI Components

### 1. Upload Section

* Drag & drop zone
* File picker
* Accept image/video formats
* File validation

### 2. Preview Area

* Image preview OR
* Video player preview

### 3. Control Panel

* Analyze button
* Reset button
* File information display

### 4. Loading State

* Spinner/progress
* “Analyzing…” message
* Disable buttons during processing

### 5. Result Display

* 🟢 Authentic badge
* 🔴 DeepFake badge
* Confidence percentage
* Processing time
* Frames analyzed (video)
* Explainability panel (NEW)

---

## Frontend Flow

```
User selects file
      ↓
JS validates type
      ↓
Send via fetch/AJAX
      ↓
Show loader
      ↓
Receive JSON
      ↓
Update UI
```

---

# ⚙️ Backend Plan (Flask)

## Why Flask

* Lightweight
* Fast setup
* Low memory
* Perfect for hackathon
* Fully offline friendly

---

## Backend Responsibilities

1. Receive uploaded file
2. Detect file type
3. Route to image/video pipeline
4. Run forensic analysis
5. Run CNN inference
6. Fuse scores
7. Return JSON response

---

# 📁 Project Structure

```
deepfake-detector/
│
├── app.py
├── train_model.py
├── models/
│   └── cnn_model.h5
├── utils/
│   ├── preprocess.py
│   ├── face_detect.py
│   ├── forensic_checks.py
│   └── video_process.py
├── dataset/
│   ├── real/
│   └── fake/
├── static/
├── templates/
└── uploads/
```

---

# 📦 Dataset Strategy (From Scratch)

## Minimum Hackathon Dataset

* Real faces: 300–400
* Fake faces: 300–400

Maintain strict class balance.

---

## Dataset Rules

* Prefer clear frontal faces
* Avoid cartoons
* Remove corrupted images
* Keep consistent format
* Ensure balance

---

# 🔄 Data Preprocessing Pipeline

## Steps

1. Load image
2. Optional face detection
3. Resize to **96×96**
4. Normalize pixels (0–1)
5. Assign label
6. Train-validation split

---

# ⚡ Stage 1 — Forensic Analysis (Fast Path)

This stage performs **rule-based artifact detection** before CNN.

## Goals

* Ultra-fast CPU execution
* No training required
* Provide additional signal
* Improve robustness

---

## Forensic Checks

### 1. Noise Consistency (Laplacian Variance)

Detects:

* oversmoothing
* GAN artifacts

Output:

```
noise_score → 0–1
```

---

### 2. Blur / Sharpness Analysis

Detects abnormal smooth regions.

Output:

```
blur_score → 0–1
```

---

### 3. Compression Artifact Heuristic

Detects suspicious encoding patterns.

Output:

```
compression_score → 0–1
```

---

## Stage-1 Output

```
forensic_score = weighted average
```

Recommended:

```
forensic_score =
   0.4 * noise +
   0.3 * blur +
   0.3 * compression
```

---

# 🤖 Stage 2 — Lightweight CNN (From Scratch)

## Design Goals

* Small model
* Fast training
* CPU friendly
* Low overfitting

---

## CNN Architecture (Recommended)

```
Input: 96×96×3
↓
Conv2D(32) + ReLU
↓
MaxPool
↓
Conv2D(64) + ReLU
↓
MaxPool
↓
Flatten
↓
Dense(64)
↓
Output(sigmoid)
```

---

## Training Configuration

* Epochs: 6
* Batch size: 16
* Optimizer: Adam
* Loss: Binary Crossentropy
* Validation split: 20%
* Early stopping recommended

---

## Training Workflow

```
dataset → preprocessing → train CNN → save model
```

Model saved as:

```
models/cnn_model.h5
```

---

# 🖼️ Image Detection Pipeline

```
Image Upload
      ↓
Preprocessing
      ↓
Forensic Analysis
      ↓
CNN Prediction
      ↓
Score Fusion
      ↓
Final Result
```

---

# 🎥 Video Detection Pipeline

## Professional Workflow

```
Video Upload
      ↓
Uniform frame sampling
      ↓
Max frames = 25
      ↓
Per-frame analysis
      ↓
Score aggregation
      ↓
Final video decision
```

---

## Frame Sampling Rules

* Uniform sampling
* Cap at 25 frames
* Early resize
* Release memory

---

## Video Aggregation

Compute:

* average forensic score
* average CNN score

---

# 🧮 Decision Fusion Engine (KEY INNOVATION)

Instead of single-model decision, use weighted fusion.

## Final Score Formula

```
final_score =
   0.7 * cnn_score +
   0.3 * forensic_score
```

---

## Decision Rule

```
if final_score > threshold:
    DeepFake
else:
    Authentic
```

Recommended threshold:

```
0.5
```

---

# 📊 Backend JSON Response

```
{
  "prediction": "DeepFake / Authentic",
  "confidence": 0.87,
  "forensic_score": 0.62,
  "cnn_score": 0.91,
  "processing_time": "2.3s",
  "file_type": "image/video",
  "frames_analyzed": 24
}
```

---

# 🧠 Explainability Panel (Judge Killer)

Frontend should display:

* CNN confidence
* Forensic score
* Final fused score
* Decision logic

This improves trust and presentation quality.

---

# 🛠️ Required Libraries

## Backend

* flask
* tensorflow
* opencv-python
* numpy
* scikit-learn
* tqdm (optional)

---

## Frontend

* HTML
* CSS
* Vanilla JS
* Optional: Bootstrap/Tailwind

---

# ⚠️ Known Limitations (Be Honest)

* Small dataset limits generalization
* No pretrained models → accuracy ceiling
* CPU-only constraint limits complexity
* Not production forensic-grade
* Face detection edge cases

---

# 🚀 Optimization Strategies

## Speed

* 96×96 images
* max 25 video frames
* tiny CNN
* batch inference
* memory cleanup

---

## Accuracy (Within Rules)

* balanced dataset
* light augmentation
* clean data
* proper normalization
* threshold tuning

---

# 🏆 Hackathon Presentation Highlights

Emphasize:

* Fully offline detection
* Privacy-preserving design
* Hybrid forensic + CNN pipeline
* Low-resource optimization
* No external dependencies
* Explainable AI output

---

# ✅ Implementation Roadmap (Strict Order)

1. Frontend upload UI
2. Flask backend skeleton
3. Dataset preparation
4. Preprocessing pipeline
5. CNN training
6. Forensic module
7. Image inference
8. Video pipeline
9. Score fusion
10. UI polish & testing

---

# 🎯 Expected Performance

On i3 CPU:

* Image accuracy: ~70–82%
* Video accuracy: ~65–78%
* Training time: manageable
* Inference: demo-ready

---

# 🔐 Compliance Checklist

Before submission:

* [ ] No pretrained weights
* [ ] No API calls
* [ ] No LLM usage
* [ ] Model trained locally
* [ ] Works offline
* [ ] CPU compatible
* [ ] Explainability visible

---

# 🚀 Final Goal

Deliver a **clean, fully offline, hybrid DeepFake detection prototype** that demonstrates:

* Strong system design
* Efficient low-resource AI
* Transparent decision making
* Professional hackathon readiness

---

**Project Status:** Hackathon Prototype — Privacy-First, Offline AI.
