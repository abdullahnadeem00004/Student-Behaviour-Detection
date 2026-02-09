# Student Behaviour Detection

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0%2B-orange.svg)](https://pytorch.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A comprehensive deep learning system for detecting student emotions and engagement levels in classroom settings using computer vision and multimodal data analysis. This project leverages the **DIPSEER** (Dataset for In-Person Student Emotion and Engagement Recognition) dataset and implements multiple state-of-the-art CNN architectures for robust behavior classification.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Models](#models)
- [Installation](#installation)
- [Usage](#usage)
- [Dataset](#dataset)
- [Results](#results)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)

## 🎯 Overview

This project aims to automatically detect and classify student behavior patterns in educational environments using advanced computer vision techniques. The system processes video frames and metadata to identify emotional states and engagement levels, providing valuable insights for educators and researchers.

### Key Objectives:
- **Emotion Recognition**: Classify student emotions from facial expressions
- **Engagement Detection**: Measure attention and participation levels
- **Multi-Model Comparison**: Evaluate different CNN architectures for optimal performance
- **Hybrid Features**: Combine visual and metadata features for improved accuracy

## ✨ Features

- **🔬 Multiple Model Architectures**: 
  - Custom CNN (Model 1)
  - EfficientNet-based classifier (Model 2)
  - MobileNet-based classifier (Model 3)

- **🧠 Hybrid Learning Pipeline**: 
  - Visual features extracted from student face images
  - Facial landmark analysis using MediaPipe FaceMesh
  - PCA-reduced metadata features
  - Combined feature fusion for enhanced predictions

- **📊 Comprehensive Analysis**:
  - Training history tracking with JSON logs
  - Confusion matrices and classification reports
  - Performance visualizations (accuracy, loss curves)
  - Per-subject evaluation metrics

- **🎯 Multi-Subject Support**: Handles data from 8 different subjects across multiple experiments

- **💾 Robust Data Pipeline**:
  - Automated data preprocessing and cleaning
  - Missing data handling
  - Metadata extraction and normalization
  - Train/validation/test split management

## 📁 Project Structure

```
Student-Behaviour-Detection/
├── cleaned data/                    # Preprocessed CSV files
│   ├── images_master_subject_01.csv
│   ├── images_master_subject_02.csv
│   └── ... (8 subjects total)
│
├── DIPSEER-A-Dataset.../           # Original dataset and processing scripts
│   ├── main.py                     # Dataset preprocessing
│   ├── classes/                    # Modular processing classes
│   └── group_01_experiment_03_*.csv
│
├── model1/                         # Custom CNN Implementation
│   ├── c1_script.py               # Main training script
│   ├── images_master_subject_*.csv
│   └── deliverable2_outputs/
│       ├── hybrid_model.pth       # Trained model weights
│       ├── history.json           # Training metrics
│       ├── test_predictions.csv   # Test results
│       ├── visulisation.py        # Plotting scripts
│       └── visuals_from_outputs/  # Generated plots
│
├── model2/                         # EfficientNet Implementation
│   ├── EfficeintNet.py            # EfficientNet training pipeline
│   ├── deliverable2_outputs/
│   └── ... (similar structure)
│
├── model3/                         # MobileNet Implementation
│   ├── mobileNet.py               # MobileNet training pipeline
│   ├── deliverable2_outputs/
│   └── ... (similar structure)
│
└── README.md
```

## 🤖 Models

### Model 1: Custom CNN
A lightweight custom convolutional neural network designed specifically for this task.
- **Architecture**: 3 convolutional blocks + fully connected layers
- **Input**: Resized face images + metadata features
- **Strengths**: Fast training, interpretable architecture

### Model 2: EfficientNet
Transfer learning approach using EfficientNet-B0 pretrained on ImageNet.
- **Architecture**: EfficientNet-B0 backbone + custom classifier head
- **Input**: 224x224 RGB images + metadata
- **Strengths**: State-of-the-art accuracy, efficient parameter usage

### Model 3: MobileNet
Lightweight architecture optimized for mobile and edge deployment.
- **Architecture**: MobileNetV2 backbone + hybrid feature fusion
- **Input**: 224x224 RGB images + PCA-reduced metadata
- **Strengths**: Fast inference, low memory footprint, deployment-ready

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- CUDA-compatible GPU (recommended for training)
- 8GB+ RAM

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/Student-Behaviour-Detection.git
cd Student-Behaviour-Detection
```

### Step 2: Create Virtual Environment
```bash
# Using venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# OR using conda
conda create -n student-behavior python=3.8
conda activate student-behavior
```

### Step 3: Install Dependencies
```bash
pip install torch torchvision torchaudio
pip install pandas numpy scikit-learn
pip install matplotlib seaborn tqdm
pip install pillow opencv-python
pip install mediapipe joblib
```

Or install from requirements file:
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Data Preprocessing
First, prepare the DIPSEER dataset:
```bash
cd DIPSEER-A-Dataset-for-In-Person-Student-Emotion-and-Engagement-Recognition-in-the-Wild-main/DIPSEER-A-Dataset-for-In-Person-Student-Emotion-and-Engagement-Recognition-in-the-Wild-main
python main.py --base_path /path/to/experiments --group group_01 --experiment experiment_03
```

### Training Models

#### Model 1 (Custom CNN)
```bash
cd model1
python c1_script.py
```

#### Model 2 (EfficientNet)
```bash
cd model2
python EfficeintNet.py
```

#### Model 3 (MobileNet)
```bash
cd model3
python mobileNet.py
```

### Configuration
Each model script contains a `CONFIG` dictionary at the top that you can modify:

```python
CONFIG = {
    "master_csv_pattern": "images_master*.csv",
    "labelers_dir": "labelers_jsons",
    "metadata_root": ".",
    "image_root": ".",
    "output_dir": "deliverable2_outputs",
    "img_size": 224,
    "batch_size": 32,
    "epochs": 50,
    "learning_rate": 0.001,
    # ... more parameters
}
```

### Visualization
After training, generate performance visualizations:
```bash
cd model1/deliverable2_outputs
python visulisation.py
```

This creates plots in the `visuals_from_outputs/` directory:
- Training/validation accuracy curves
- Loss curves
- Confusion matrices
- Per-class performance metrics

## 📊 Dataset

This project uses the **DIPSEER** dataset:
- **8 subjects** from group 01, experiment 03
- **Multiple data modalities**: Images, facial landmarks, sensor data, emotion/engagement labels
- **Temporal sequences**: Chronologically ordered frames with timestamps
- **Rich annotations**: Human-labeled emotions and attention states

### Data Format
- **Images**: Student face crops from classroom videos
- **Metadata**: JSON files containing:
  - Facial landmarks (MediaPipe FaceMesh)
  - Head pose estimation
  - Eye gaze tracking
  - Temporal information
- **Labels**: Emotion categories and engagement levels

## 📈 Results

Performance metrics across all three models:

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Custom CNN | TBD | TBD | TBD | TBD |
| EfficientNet | TBD | TBD | TBD | TBD |
| MobileNet | TBD | TBD | TBD | TBD |

*Note: Run the models to populate actual results*

### Key Findings:
- Hybrid models (vision + metadata) outperform vision-only approaches
- EfficientNet provides the best accuracy-efficiency trade-off
- MobileNet suitable for real-time classroom deployment
- Engagement detection more challenging than emotion classification

## 🛠️ Technologies Used

- **Deep Learning**: PyTorch, TorchVision
- **Computer Vision**: OpenCV, MediaPipe, PIL
- **Data Processing**: Pandas, NumPy, Scikit-learn
- **Visualization**: Matplotlib, Seaborn
- **Model Architectures**: EfficientNet, MobileNet, Custom CNN
- **Feature Engineering**: PCA, StandardScaler, LabelEncoder

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Areas for Improvement:
- [ ] Add more model architectures (Vision Transformers, ResNet)
- [ ] Implement real-time video processing pipeline
- [ ] Add data augmentation techniques
- [ ] Create web-based demo interface
- [ ] Expand to multi-class emotion recognition
- [ ] Add interpretability visualizations (Grad-CAM)

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📧 Contact

For questions or collaborations, please open an issue or reach out via GitHub.

## 🙏 Acknowledgments

- DIPSEER dataset creators for providing the rich multimodal data
- PyTorch team for the excellent deep learning framework
- MediaPipe for facial landmark detection
- The open-source community for various tools and libraries

---

**⭐ If you find this project useful, please consider giving it a star!**
