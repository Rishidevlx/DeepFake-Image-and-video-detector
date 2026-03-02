document.addEventListener('DOMContentLoaded', () => {
    // DOM Elements
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');

    const uploadSection = document.getElementById('upload-section');
    const analysisSection = document.getElementById('analysis-section');

    const mediaPreview = document.getElementById('media-preview');
    const fileInfo = document.getElementById('file-info');

    const analyzeBtn = document.getElementById('analyze-btn');
    const resetBtn = document.getElementById('reset-btn');

    const loadingState = document.getElementById('loading-state');
    const resultSection = document.getElementById('result-section');

    // Interactive 3D Elements
    const blob = document.getElementById('blob');
    const panels = document.querySelectorAll('.panel');

    // State
    let currentFile = null;

    // --- Interactive Mouse Effects ---

    // 1. Mouse follower blob
    if (blob) {
        document.body.addEventListener('mousemove', (e) => {
            const { clientX, clientY } = e;
            blob.animate({
                left: `${clientX}px`,
                top: `${clientY}px`
            }, { duration: 3000, fill: "forwards" });
        });
    }

    // 2. 3D Tilt Effect on Panels
    panels.forEach(panel => {
        panel.addEventListener('mousemove', (e) => {
            const rect = panel.getBoundingClientRect();
            const x = e.clientX - rect.left; // x position within the element
            const y = e.clientY - rect.top;  // y position within the element

            const centerX = rect.width / 2;
            const centerY = rect.height / 2;

            const rotateX = ((y - centerY) / centerY) * -5; // Max 5 deg rotation
            const rotateY = ((x - centerX) / centerX) * 5;

            panel.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateZ(10px)`;
        });

        panel.addEventListener('mouseleave', () => {
            panel.style.transform = `perspective(1000px) rotateX(0) rotateY(0) translateZ(0)`;
            panel.style.transition = 'transform 0.5s ease';
        });

        panel.addEventListener('mouseenter', () => {
            panel.style.transition = 'transform 0.1s ease'; // Snappier follow
        });
    });

    // --- Drag and Drop Handlers ---

    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
    });

    dropZone.addEventListener('drop', (e) => {
        let dt = e.dataTransfer;
        let files = dt.files;
        handleFiles(files);
    });

    // --- Click to Upload ---
    dropZone.addEventListener('click', () => {
        fileInput.click();
    });

    fileInput.addEventListener('change', function () {
        handleFiles(this.files);
    });

    // --- File Handling ---
    function handleFiles(files) {
        if (files.length === 0) return;

        const file = files[0];

        // Validate type
        const isImage = file.type.startsWith('image/');
        const isVideo = file.type.startsWith('video/');

        if (!isImage && !isVideo) {
            alert('Please upload a valid image or video file.');
            return;
        }

        currentFile = file;

        // Update UI info
        const fileSize = (file.size / (1024 * 1024)).toFixed(2);
        fileInfo.textContent = `${file.name} (${fileSize} MB)`;

        // Generate Preview
        createPreview(file, isImage, isVideo);

        // Switch Panels
        uploadSection.classList.remove('active');
        analysisSection.classList.add('active');
        // Reset transform on section switch
        analysisSection.style.transform = `perspective(1000px) rotateX(0) rotateY(0) translateZ(0)`;

        // Reset analysis state
        loadingState.classList.add('hidden');
        resultSection.classList.add('hidden');
        analyzeBtn.disabled = false;
        analyzeBtn.innerHTML = '<i class="fa-solid fa-radar"></i> Initialize Scan';
    }

    function createPreview(file, isImage, isVideo) {
        mediaPreview.innerHTML = ''; // Clear previous

        const fileURL = URL.createObjectURL(file);

        if (isImage) {
            const img = document.createElement('img');
            img.src = fileURL;
            mediaPreview.appendChild(img);
        } else if (isVideo) {
            const video = document.createElement('video');
            video.src = fileURL;
            video.controls = true;
            video.muted = true;
            mediaPreview.appendChild(video);
        }
    }

    // --- Reset Flow ---
    resetBtn.addEventListener('click', () => {
        currentFile = null;
        fileInput.value = '';
        analysisSection.classList.remove('active');
        uploadSection.classList.add('active');
        uploadSection.style.transform = `perspective(1000px) rotateX(0) rotateY(0) translateZ(0)`;

        // Clear URLs to prevent memory leaks
        const media = mediaPreview.querySelector('img, video');
        if (media && media.src) {
            URL.revokeObjectURL(media.src);
        }
    });

    // --- Analysis Flow (Flask Backend) ---
    analyzeBtn.addEventListener('click', async () => {
        if (!currentFile) return;

        // UI Loading State
        analyzeBtn.disabled = true;
        analyzeBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';
        loadingState.classList.remove('hidden');
        resultSection.classList.add('hidden');

        // Prepare File for Upload
        const formData = new FormData();
        formData.append('file', currentFile);

        try {
            // Hit the real backend (app.py)
            const response = await fetch('/analyze', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errData = await response.json();
                throw new Error(errData.error || 'Server Analysis Failed');
            }

            const data = await response.json();

            // Update UI with real results
            displayResults(data);

            // Hide loader, show results
            loadingState.classList.add('hidden');
            resultSection.classList.remove('hidden');
            analyzeBtn.innerHTML = '<i class="fa-solid fa-check"></i> Analysis Complete';

        } catch (error) {
            console.error('Analysis Error:', error);
            alert(`Error: ${error.message}`);

            // Reset UI on failure
            loadingState.classList.add('hidden');
            analyzeBtn.disabled = false;
            analyzeBtn.innerHTML = '<i class="fa-solid fa-radar"></i> Initialize Scan';
        }
    });

    function displayResults(data) {
        // 1. Final Badge
        const badge = document.getElementById('final-badge');
        const isFake = data.prediction === "DeepFake";

        badge.className = 'badge'; // reset
        if (isFake) {
            badge.classList.add('danger');
            badge.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i> DeepFake Detected';
        } else {
            badge.classList.add('success');
            badge.innerHTML = '<i class="fa-solid fa-shield-check"></i> Authentic Media';
        }

        // 2. Main Dashboard Execution Ring
        const ringCircle = document.getElementById('threat-ring');
        const confText = document.getElementById('confidence-text');
        const evalStatus = document.getElementById('eval-status');

        let rawScore = isFake ? data.confidence : (100 - data.confidence);

        // Circumference of r=80 is ~502
        const circumference = 502;
        const offset = circumference - (rawScore / 100) * circumference;

        // Render ring animation
        setTimeout(() => {
            ringCircle.style.strokeDashoffset = offset;

            // Apply thematic colors
            if (rawScore > 50) {
                ringCircle.style.stroke = "var(--danger)";
                evalStatus.textContent = "High-Risk Metrics Detected";
                evalStatus.style.color = "var(--danger)";
            } else {
                ringCircle.style.stroke = "var(--success)";
                evalStatus.textContent = "Metrics within normal parameters";
                evalStatus.style.color = "var(--success)";
            }
        }, 100);

        confText.textContent = `${Number(data.confidence).toFixed(1)}%`;

        // 3. Explainability Panel Stats
        document.getElementById('cnn-score').textContent = `${Number(data.cnn_score).toFixed(1)}%`;
        document.getElementById('forensic-score').textContent = `${Number(data.forensic_score).toFixed(1)}%`;
        document.getElementById('proc-time').textContent = data.processing_time;
        document.getElementById('frames-count').textContent = data.frames_analyzed;
    }
});
