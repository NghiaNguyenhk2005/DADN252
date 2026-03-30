# STAGE 1: The Builder (Heavy)
FROM python:3.10-slim AS python-builder
WORKDIR /install
COPY requirements.txt .
# Install tensorflow-cpu to save ~2GB of space
RUN pip install --no-cache-dir --prefix=/install tensorflow-cpu opencv-python-headless numpy

# STAGE 2: The Final Runner (Light)
FROM node:20-slim
WORKDIR /app

# Install only the essential runtime libraries for OpenCV
RUN apt-get update && apt-get install -y \
    python3 \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy the Python libraries from the builder stage
COPY --from=python-builder /install /usr/local

# Copy Node.js dependency files and install
COPY package*.json ./
RUN npm install --production

# Copy the rest of your application code
COPY . .

# Ensure the uploads folder exists with correct permissions
RUN mkdir -p uploads && chmod 777 uploads

EXPOSE 3000
CMD ["node", "server.js"]