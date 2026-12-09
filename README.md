<div align="center">

# 🛡️ DeepGuard — DeepFakeDetect

### AI-powered deepfake image detection with a CNN, FastAPI and a clean web interface

![Python](https://img.shields.io/badge/Python-3.10--3.12-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-CNN-FF6F00?logo=tensorflow&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

[Demo](#-demo) · [Features](#-features) · [How It Works](#-how-it-works) · [Quick Start](#-quick-start) · [Troubleshooting](#-troubleshooting)

</div>

---

## 📖 About

**DeepFakeDetect** (web name: **DeepGuard**) is a web-based deepfake image detection system. A user uploads an image, the system detects the face, and a Convolutional Neural Network (CNN) classifies the image as **REAL** or **FAKE**. The result is shown with a confidence score and the real and fake probabilities.

The project is built with **FastAPI** for the backend and **TensorFlow** for the CNN model. It is intended for learning, research, and basic media verification.

---

## 🎬 Demo

### Home Page

Users land on a clean dark interface where they can choose an image to upload.

<p align="center">
  <img src="assets/home.png" alt="DeepGuard home page" width="90%">
</p>

### Detection Result

After upload, the face is detected (green box) and the model returns the prediction, confidence, and probabilities.

<p align="center">
  <img src="assets/result.png" alt="DeepGuard detection result showing FAKE with 67.42% confidence" width="55%">
</p>

> ⚠️ The result above is a sample output from the model. Predictions are probabilistic and may contain errors.

---

## ✨ Features

- 📤 **Easy upload:** supports JPG, PNG and WEBP images
- 🙂 **Face detection:** the detected face is highlighted with a green box
- 🧠 **CNN classification:** predicts **REAL** or **FAKE**
- 📊 **Detailed output:** confidence, real probability and fake probability
- ⚡ **FastAPI backend:** quick responses and built-in API docs at `/docs`
- 🌙 **Modern UI:** responsive dark-themed interface

---

## 🔍 How It Works

```mermaid
flowchart TD
    A[User] --> B[Upload Image]
    B --> C[Web Interface]
    C --> D[FastAPI]
    D --> E["Image Preprocessing<br/>Resize 200x200 · RGB Conversion · Normalization"]
    E --> F[CNN Model]
    F --> G[Classification]
    G --> H[REAL]
    G --> I[FAKE]
    H --> J["Prediction Result + Confidence Score"]
    I --> J
```

<details>
<summary><b>👉 Click to see the step-by-step pipeline</b></summary>

<br>

| Step | Stage | Description |
|---|---|---|
| 1 | **Upload** | The user selects a JPG, PNG or WEBP image in the web interface. |
| 2 | **API request** | The interface sends the image to the FastAPI backend. |
| 3 | **Preprocessing** | The image is resized to **200 x 200**, converted to **RGB**, and normalized. |
| 4 | **CNN model** | The processed image is passed to the trained CNN. |
| 5 | **Classification** | The model outputs a **REAL** or **FAKE** label. |
| 6 | **Result** | The label, confidence score, and probabilities are shown to the user. |

</details>

---

## ✅ Requirements

- **Python 3.10, 3.11 or 3.12 (64-bit)**. TensorFlow does not provide packages for newer Python versions (for example 3.13+), so installation fails on them.
- Git
- pip

---

## 🚀 Quick Start

### 1️⃣ Clone the repository

```bash
git clone https://github.com/mahir-iitp/DeepFakeDetect.git
cd DeepFakeDetect
```

### 2️⃣ Create a virtual environment

<details open>
<summary><b>🪟 Windows (PowerShell)</b></summary>

```powershell
py -3.12 -m venv venv
venv\Scripts\activate
```

</details>

<details>
<summary><b>🐧 Linux / 🍎 macOS</b></summary>

```bash
python3.12 -m venv venv
source venv/bin/activate
```

</details>

The terminal prompt should now start with `(venv)`. Confirm the version:

```bash
python --version
```

It must show Python 3.10, 3.11 or 3.12.

### 3️⃣ Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4️⃣ Verify TensorFlow

```bash
python -c "import tensorflow as tf; print(tf.__version__)"
```

### 5️⃣ Run the app

```bash
uvicorn main:app --reload
```

> If the main file or app object has a different name, replace `main:app` with `<file_name>:<app_object>`.

### 6️⃣ Open in the browser

| Page | URL |
|---|---|
| 🌐 Web interface | http://127.0.0.1:8000 |
| 📚 API docs | http://127.0.0.1:8000/docs |

---

## 🧪 Usage

1. Open the web interface.
2. Click **Choose Image** and select a JPG, PNG or WEBP file.
3. Click **Detect Image**.
4. Read the result: **REAL** or **FAKE**, with confidence and probabilities.

### Example result

```json
{
  "prediction": "FAKE",
  "confidence": 67.42,
  "real_probability": 32.58,
  "fake_probability": 67.42
}
```

---

## 📁 Project Structure

<details>
<summary><b>👉 Click to expand</b></summary>

```
DeepFakeDetect/
├── assets/              # README screenshots
│   ├── home.png
│   └── result.png
├── main.py              # FastAPI application
├── model/               # Trained CNN model files
├── static/              # Web interface assets
├── templates/           # HTML pages
├── requirements.txt     # Python dependencies
└── README.md
```

The structure above is a guide and may differ slightly from the actual folders.

</details>

---

## 🛠️ Troubleshooting

<details>
<summary><b>❌ No matching distribution found for tensorflow</b></summary>

The virtual environment uses an unsupported Python version. Run `python --version`. If it is not 3.10–3.12, delete the `venv` folder and recreate it:

```powershell
deactivate
Remove-Item -Recurse -Force venv
py -3.12 -m venv venv
venv\Scripts\activate
```

</details>

<details>
<summary><b>❌ ModuleNotFoundError: No module named 'tensorflow'</b></summary>

The virtual environment is not active. Activate it with `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Linux/macOS). The prompt should start with `(venv)`.

</details>

<details>
<summary><b>❌ PowerShell blocks the activate script</b></summary>

Run this once, then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

</details>

<details>
<summary><b>❌ git clone or cd fails</b></summary>

Check that the URL is exactly `https://github.com/mahir-iitp/DeepFakeDetect.git` and that the repository is public. Folder names are case-sensitive on Linux and macOS, so use `DeepFakeDetect`.

</details>

<details>
<summary><b>❌ uvicorn not found or upload form error</b></summary>

```bash
pip install uvicorn python-multipart
```

</details>

<details>
<summary><b>❌ Model file not found</b></summary>

Confirm the trained model file exists in the model folder and that the path in the code matches.

</details>

---

## ⚠️ Limitations

- The model supports **image** deepfake detection only.
- Accuracy depends on the training data and may be lower for images from generation methods the model has not seen.
- Results are probabilistic and should not be treated as proof of authenticity or manipulation.

---

## 🤝 Contributing

Contributions are welcome. Users who wish to contribute can:

1. Fork the repository
2. Create a branch: `git checkout -b feature-name`
3. Commit their changes
4. Push the branch and open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

<div align="center">

**Developed by Mahir** · [GitHub: mahir-iitp](https://github.com/mahir-iitp)

⭐ If this project is useful, consider giving the repository a star.

</div>
