# ♻️ DADN252 — AI-Powered Smart Bin System

A high-performance **Smart Bin Management System** developed within the Cybersecurity program at **Ho Chi Minh City University of Technology (HCMUT)**.  
This system integrates **AI-based waste classification**, **real-time MQTT communication**, and a **scalable FastAPI backend**.

---

## 📖 Overview

DADN252 is designed to automate waste sorting using computer vision and IoT integration. The system connects hardware (ESP32 + camera) with cloud services and backend infrastructure to deliver real-time classification and monitoring.

---

## 🗂️ Project Structure

```
DADN252/
│
├── AI Server/          # MQTT communication + AI image processing service
├── DADN_BE_SERVER/     # FastAPI backend (APIs, database, orchestration)
├── .env                # Environment variables (excluded from Git)
├── .gitignore          # Ignore sensitive files & virtual environments
├── requirements.txt    # Python dependencies
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/NghiaNguyenhk2005/DADN252.git
cd DADN252
```

---

### 2️⃣ Environment Configuration

#### 🔹 AI Server `.env`

Create a `.env` file inside `AI Server/`:

```env
# --- Adafruit IO ---
ADAFRUIT_USER=your_username
ADAFRUIT_KEY=your_aio_key
ADAFRUIT_IO_URL=io.adafruit.com
ADAFRUIT_IO_PORT=1883

# --- MQTT Feeds ---
FEED_SUB=your_username/feeds/smartbin-dot-drop
FEED_PUB=your_username/feeds/smartbin-result

# --- Device & AI Endpoints ---
CAMERA_URL=http://your_device_ip/capture
PREDICT_API_URL=http://localhost:8000/predict
```

---

#### 🔹 Backend `.env` (`DADN_BE_SERVER/`)

```env
# --- Database ---
MONGO_URI=mongodb+srv://user:password@cluster.mongodb.net/database

# --- Cloudinary ---
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret

# --- Adafruit Integration ---
ADAFRUIT_AIO_USERNAME=your_username
ADAFRUIT_AIO_KEY=your_aio_key

# --- Security ---
JWT_SECRET=your_random_secure_string
```

---

### 3️⃣ Install Dependencies

#### Create virtual environment (`DADN252/`)

```bash
python -m venv venv
```

#### Activate environment

- **Windows**
```bash
.\venv\Scripts\activate
```

- **Linux / macOS**
```bash
source venv/bin/activate
```

#### Install required packages

```bash
pip install -r requirements.txt
```

---

## 🚀 Key Features

- 📡 **Real-time MQTT Communication**  
  Subscribe and publish data via Adafruit IO feeds

- 🧠 **AI Waste Classification**  
  Capture and classify waste images automatically

- 🔐 **Secure Configuration**  
  Environment variables managed via `python-dotenv`

- ⚡ **FastAPI Backend**  
  Asynchronous, scalable, and low-latency API system

---

## 👨‍💻 Contributors

- **Nguyễn Lê Nguyên** — Backend Development (`DADN_BE_SERVER`)  
- **Nguyễn Đức Nghĩa** — AI Server & MQTT Integration  

---

## 🏫 Institution

**Ho Chi Minh City University of Technology (HCMUT)**

---

## 📌 Git Workflow

```bash
git add README.md
git commit -m "Add project documentation"
git push origin main
```

---

## 📎 Notes

- Never commit `.env` files or sensitive credentials  
- Ensure your IoT device (ESP32/Camera) is reachable via `CAMERA_URL`  
- Use port **8883** if MQTT SSL is required  
