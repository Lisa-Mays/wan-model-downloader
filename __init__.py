"""
ComfyUI custom node: auto-downloads Wan2.1 I2V models on startup
"""
import os, urllib.request, threading

BASE = "/app/ComfyUI/models"
MODELS = [
    (
        "http://192.168.0.157:8765/umt5_xxl_fp8_e4m3fn_scaled.safetensors",
        f"{BASE}/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors",
        "T5 encoder (6.7GB)"
    ),
    (
        "http://192.168.0.157:8765/clip_vision_h.safetensors",
        f"{BASE}/clip_vision/clip_vision_h.safetensors",
        "CLIP Vision (1.3GB)"
    ),
    (
        "https://huggingface.co/city96/Wan2.1-I2V-14B-480P-gguf/resolve/main/wan2.1-i2v-14b-480p-Q4_K_M.gguf",
        f"{BASE}/diffusion_models/wan2.1-i2v-14b-480p-Q4_K_M.gguf",
        "Wan GGUF (11GB)"
    ),
]

def _download_models():
    for url, dest, label in MODELS:
        if os.path.exists(dest):
            size = os.path.getsize(dest)
            print(f"[WanDownloader] SKIP {label} already exists ({size/1e9:.2f} GB)")
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        print(f"[WanDownloader] START {label} from {url}")
        try:
            urllib.request.urlretrieve(url, dest + ".tmp")
            os.rename(dest + ".tmp", dest)
            print(f"[WanDownloader] DONE {label} -> {dest}")
        except Exception as e:
            print(f"[WanDownloader] ERROR {label}: {e}")

t = threading.Thread(target=_download_models, daemon=True)
t.start()

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
