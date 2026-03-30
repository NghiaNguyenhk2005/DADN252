# 🗑️ AI Waste Classifier IoT Gateway

A real-time IoT solution that classifies waste into **Recycle** or **Organic** using a YoloBoard (ESP32-S3), a Node.js backend, and a TensorFlow-based AI model.

## 🚀 Features
* **Hardware Integration:** Captures images via YoloBoard (ESP32-S3) camera.
* **AI Inference:** Python script using TensorFlow/Keras for image classification.
* **Real-time Updates:** Socket.io bridge to push results to the dashboard instantly.
* **Containerized:** Fully Dockerized environment for consistent deployment.

---

## 🛠️ System Architecture
1. **Edge:** YoloBoard captures a JPEG and sends it via a `POST` request.
2. **Gateway:** Node.js (Express) receives the image and spawns a Python child process.
3. **AI Layer:** `predict.py` processes the image and returns the classification label.
4. **Web Layer:** The result is emitted via WebSockets to the `index.html` dashboard.

---

## 📦 Installation & Setup

### 1. Prerequisites
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.
* YoloBoard / ESP32-S3 hardware.

### 2. Run with Docker (Recommended)
Build and run the entire gateway with these commands:

# 1. Build the image
docker build -t waste-ai-gateway .

# 2. Run the container (Maps port 3000)
docker run -d -p 3000:3000 --name waste-gateway waste-ai-gateway

The dashboard will be available at: `http://localhost:3000`

### 3. Local Development (Manual)
If you prefer running without Docker:
1. **Backend:** Run `npm install` then `node server.js`.
2. **AI:** Create a `venv`, then `pip install -r requirements.txt`.
3. **Environment:** Ensure `python3` (Linux/Docker) or `python` (Windows) is in your PATH.

---

## 🔌 4. Hardware Configuration (YoloBoard)
Update the following variables in your Arduino (`.ino`) sketch before uploading:
* **ssid**: Your WiFi Name.
* **password**: Your WiFi Password.
* **serverUrl**: `http://<YOUR_COMPUTER_IP>:3000/predict` 
  *(Use `ipconfig` in terminal to find your IPv4 address).*

---

## 📝 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/predict` | Receives `multipart/form-data` with an `image` field. |
| `GET` | `/` | Serves the Live Web Dashboard. |

---

## 📂 Project Structure
```text
my-express-app/
├── public/
│   └── index.html      # Real-time Web Dashboard
├── uploads/            # Temporary storage for images
├── server.js           # Node.js Express & Socket.io Server
├── predict.py          # AI Inference Script
├── requirements.txt    # Python Dependencies
├── Dockerfile          # Container Configuration
└── README.md           # Documentation