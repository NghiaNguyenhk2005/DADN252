const express = require('express');
const multer = require('multer');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const http = require('http');
const { Server } = require('socket.io');

const app = express();
const server = http.createServer(app);
const io = new Server(server, {
    cors: { origin: "*" } // Crucial for your Web App to connect from a different port
});

io.on('connection', (socket) => {
    console.log('🌐 Web Dashboard connected:', socket.id);
});

// Configure Multer: Limit file size to 5MB to prevent Dos attacks
const upload = multer({ 
    dest: 'uploads/',
    limits: { fileSize: 5 * 1024 * 1024 } 
});

app.post('/predict', upload.single('image'), (req, res) => {
    if (!req.file) {
        return res.status(400).json({ error: 'No image uploaded.' });
    }

    const imagePath = path.join(__dirname, req.file.path);
    console.log(`Received image from YoloBoard: ${req.file.filename}`);

    // 1. Start Python process
    const pythonProcess = spawn('python3', ['predict.py', imagePath]);

    let predictionData = "";
    let errorData = "";

    // Set a timeout (10 seconds) so a stuck AI process doesn't kill your server
    const timer = setTimeout(() => {
        pythonProcess.kill();
        res.status(504).json({ error: "AI Inference timed out" });
    }, 10000);

    pythonProcess.stdout.on('data', (data) => {
        predictionData += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        errorData += data.toString();
    });

    pythonProcess.on('close', (code) => {
        clearTimeout(timer);
        
        // Clean up the image file immediately
        fs.unlink(imagePath, (err) => {
            if (err) console.error("File cleanup error:", err);
        });

        if (code !== 0) {
            console.error(`Python exited with code ${code}: ${errorData}`);
            return res.status(500).json({ error: "AI processing failed" });
        }

        const result = predictionData.trim();

        // 2. Broadcast to all connected Web Apps
        io.emit('waste_detected', {
            label: result,
            time: new Date().toLocaleTimeString(),
            raw_score: result === "Recycle" ? 1 : 0 // Useful for charts
        });

        // 3. Respond to the YoloBoard
        res.json({ 
            success: true, 
            prediction: result 
        });
        
        console.log(`Result: ${result}`);
    });
});

// Basic health check for your web app
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
    console.log(`
    🚀 Full IoT Gateway Active
    --------------------------
    Endpoint:  POST http://localhost:${PORT}/predict
    Socket.io: Listening for dashboard connections
    --------------------------
    `);
});