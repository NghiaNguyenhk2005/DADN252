import time
import requests
import paho.mqtt.client as mqtt
from datetime import datetime
import os

# --- CONFIG ---
load_dotenv()

ADAFRUIT_IO_URL  = os.getenv("ADAFRUIT_IO_URL")
ADAFRUIT_IO_PORT = int(os.getenv("ADAFRUIT_IO_PORT", 1883))
ADAFRUIT_USER    = os.getenv("ADAFRUIT_USER")
ADAFRUIT_KEY     = os.getenv("ADAFRUIT_KEY")
FEED_SUB         = os.getenv("FEED_SUB")
FEED_PUB         = os.getenv("FEED_PUB")

CAMERA_URL       = os.getenv("CAMERA_URL")
PREDICT_API_URL  = os.getenv("PREDICT_API_URL")

# --- CALLBACKS ---

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"[SUCCESS] Connected to Adafruit. Monitoring {FEED_SUB}...")
        client.subscribe(FEED_SUB)
    else:
        print(f"[-] Connection failed. Code: {rc}")
def on_message(client, userdata, msg):
    value = msg.payload.decode("utf-8")
    print(f"\n[TRIGGER] Received: {value}")

    # Only run the pipeline if the value is '1'
    # This prevents an infinite loop when we reset it to '0' later
    if value == "0":
        return

    # 1. DOWNLOAD IMAGE
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"capture_{timestamp}.jpg"
    
    try:
        print(f"[*] Grabbing frame from camera...")
        img_resp = requests.get(CAMERA_URL, timeout=5)
        
        if img_resp.status_code == 200:
            with open(filename, 'wb') as f:
                f.write(img_resp.content)
            print(f"[OK] Saved {filename}")

            # 2. API CONSUME MULTIPART FORM DATA
            print(f"[*] Uploading to AI API: {PREDICT_API_URL}")
            with open(filename, 'rb') as img_file:
                files = {'file': (filename, img_file, 'image/jpeg')}
                api_resp = requests.post(PREDICT_API_URL, files=files, timeout=15)

            if api_resp.status_code == 200:
                result = api_resp.json()
                print(f"[AI RESULT] {result}") 
                
                # --- NEW: RESET FEED TO 0 ---
                print(f"[*] Resetting {FEED_SUB} to 0...")
                client.publish(FEED_SUB, "0") 
                # ----------------------------
                
            else:
                print(f"[-] API Error {api_resp.status_code}: {api_resp.text}")
        else:
            print(f"[-] Camera Offline. Status: {img_resp.status_code}")

    except Exception as e:
        print(f"[-] Pipeline Error: {e}")

# --- MAIN ENGINE ---
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message
client.username_pw_set(ADAFRUIT_USER, ADAFRUIT_KEY)

try:
    client.connect(ADAFRUIT_IO_URL, ADAFRUIT_IO_PORT, keepalive=60)
    print(">>> AI Server Active. Waiting for SmartBin trigger...")
    client.loop_forever()
except KeyboardInterrupt:
    print("\n[INFO] Exiting...")