# DeepFakeDetect

DeepFakeDetect is a web-based deepfake image detection system. A user uploads an image through the web interface, and the system uses a Convolutional Neural Network (CNN) to classify it as **REAL** or **FAKE**, returning a confidence score with the result.

The project is built with **FastAPI** for the backend and a **TensorFlow CNN model** for classification. It is intended for learning, research, and basic media verification.

---

## Features

- Image upload through a simple web interface
- Automatic image preprocessing (resize, RGB conversion, normalization)
- CNN-based classification into Real or Fake
- Prediction result displayed together with a confidence score
- FastAPI backend with automatic interactive API documentation

---

## How It Works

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

1. The user uploads an image on the web interface.
2. The interface sends the image to the FastAPI backend.
3. The backend preprocesses the image:
   - resizes it to **200 x 200** pixels
   - converts it to **RGB**
   - normalizes the pixel values
4. The processed image is passed to the trained CNN model.
5. The model classifies the image as **REAL** or **FAKE**.
6. The prediction and its confidence score are returned to the user.

---

## Requirements

- **Python 3.10, 3.11 or 3.12 (64-bit)**. TensorFlow does not provide packages for newer Python versions (for example 3.13+), so installation fails on them.
- Git
- pip (Python package manager)

Check the installed versions:

```bash
python --version
```

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/mahir-iitp/DeepFakeDetect.git
cd DeepFakeDetect
```

**2. Create a virtual environment with a supported Python version**

Windows (PowerShell):

```powershell
py -3.12 -m venv venv
venv\Scripts\activate
```

Linux / macOS:

```bash
python3.12 -m venv venv
source venv/bin/activate
```

After activation, the terminal prompt starts with `(venv)`. Confirm the version before continuing:

```bash
python --version
```

The output must show Python 3.10, 3.11 or 3.12.

**3. Install dependencies**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**4. Verify TensorFlow**

```bash
python -c "import tensorflow as tf; print(tf.__version__)"
```

---

## Usage

**1. Start the FastAPI server**

```bash
uvicorn main:app --reload
```

> If the main application file or app object has a different name, replace `main:app` with `<file_name>:<app_object>`.

**2. Open the application**

- Web interface: http://127.0.0.1:8000
- Interactive API docs: http://127.0.0.1:8000/docs

**3. Detect a deepfake**

1. Click upload and select an image (JPG or PNG).
2. Submit the image.
3. The result appears as **REAL** or **FAKE** with a confidence score.

---

## Example Output

```json
{
  "prediction": "FAKE",
  "confidence": 0.93
}
```

---

## Project Structure

```
DeepFakeDetect/
├── main.py              # FastAPI application
├── model/               # Trained CNN model files
├── static/              # Web interface assets
├── templates/           # HTML pages
├── requirements.txt     # Python dependencies
└── README.md
```

> The structure above is a guide. It should be adjusted to match the actual folders in the repository.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `No matching distribution found for tensorflow` | The virtual environment uses an unsupported Python version. Run `python --version`. If it is not 3.10-3.12, delete the `venv` folder and recreate it with `py -3.12 -m venv venv`. |
| `ModuleNotFoundError: No module named 'tensorflow'` | The virtual environment is not active. Activate it (`venv\Scripts\activate` on Windows) and the prompt should start with `(venv)`. |
| PowerShell blocks `activate` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again. |
| `git clone` fails | Check that the URL is exactly `https://github.com/mahir-iitp/DeepFakeDetect.git` and that the repository is public. |
| `cd DeepFakeDetect` fails | Folder names are case-sensitive on Linux and macOS. Use the exact name `DeepFakeDetect`. |
| `uvicorn` not found | Run `pip install uvicorn` or reinstall the requirements. |
| Upload fails with a form-data error | Run `pip install python-multipart`. |
| Model file not found | Confirm the trained model file is present in the model folder. |

---

## Limitations

- The model is trained for image-based deepfake detection only.
- Prediction accuracy depends on the training data and may be lower on images from generation methods the model has not seen.
- Results are probabilistic and should not be treated as definitive proof.

---

## Contributing

Contributions are welcome. Users who wish to contribute can:

1. Fork the repository
2. Create a new branch (`git checkout -b feature-name`)
3. Commit their changes
4. Push the branch and open a Pull Request

---

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

---

## Author

Developed by **Mahir** — [GitHub: mahir-iitp](https://github.com/mahir-iitp)
