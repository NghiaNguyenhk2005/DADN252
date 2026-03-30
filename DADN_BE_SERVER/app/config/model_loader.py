# import os
# os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
# os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

# from keras.models import load_model



# # Load AI model 1 lần duy nhất để tái sử dụng
# print("Loading TF Model...")
# model = load_model("E:/Webs_252/DADN/AI_server/AI_Server/smart-bin-backend/app/core/waste_cnn_model.keras")
# LABELS = ["non-recycle", "recycle"]


import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

from keras.models import load_model

# 1. Get the absolute path of the directory where this file (model_loader.py) is
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# 2. Go up one level to 'app/', then down into 'core/'
MODEL_PATH = os.path.join(CURRENT_DIR, "..", "core", "clean_model.keras")

# 3. (Optional but recommended) Check if the file exists before loading
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Could not find model at {os.path.abspath(MODEL_PATH)}")

# 4. Load the model
model = load_model(MODEL_PATH)
LABELS = ["non-recycle", "recycle"]
