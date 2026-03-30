#include <WiFi.h>
#include <HTTPClient.h>
#include "esp_camera.h" // Assuming you are using the standard ESP32-CAM header

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

// Use your computer's LOCAL IP (from ipconfig)
// Example: "http://192.168.1.15:3000/predict"
const char* serverUrl = "http://YOUR_COMPUTER_IP:3000/predict"; 

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");
}

void captureAndSend() {
  camera_fb_t * fb = esp_camera_fb_get();
  if (!fb) {
    Serial.println("Camera capture failed");
    return;
  }

  WiFiClient client;
  HTTPClient http;
  
  http.begin(client, serverUrl);
  
  // Construct the multipart/form-data boundary
  String boundary = "----WasteClassifierBoundary";
  http.addHeader("Content-Type", "multipart/form-data; boundary=" + boundary);

  // Build the body parts
  String head = "--" + boundary + "\r\nContent-Disposition: form-data; name=\"image\"; filename=\"capture.jpg\"\r\nContent-Type: image/jpeg\r\n\r\n";
  String tail = "\r\n--" + boundary + "--\r\n";
  
  // Calculate total length
  uint32_t extraLen = head.length() + tail.length();
  uint32_t totalLen = fb->len + extraLen;

  // Send the request
  int httpResponseCode = http.sendRequest("POST", (uint8_t*)head.c_str(), head.length(), fb->buf, fb->len, (uint8_t*)tail.c_str(), tail.length());

  if (httpResponseCode > 0) {
    Serial.printf("Response: %d\n", httpResponseCode);
    String response = http.getString();
    Serial.println(response);
  } else {
    Serial.printf("Error: %s\n", http.errorToString(httpResponseCode).c_str());
  }

  http.end();
  esp_camera_fb_return(fb); // Free memory
}

void loop() {
  // Capture an image every 5 seconds for testing
  captureAndSend();
  delay(5000);
}