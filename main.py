import os
import json
import torch
from PIL import Image
from transformers import AutoProcessor, Qwen2VLForConditionalGeneration
from mineru_vl_utils import MinerUClient

IMAGE_DIR = r"C:\Users\LEGION\project mis\project\table_vector\output_images"
OUTPUT_JSON = "mineru_0_to_40.json"
MODEL_NAME = "opendatalab/MinerU2.5-2509-1.2B"

MAX_SIDE = 1400
MAX_NEW_TOKENS = 256
MAX_PAGES = 40   # run only first 40 pages

print("Using device:", "cuda" if torch.cuda.is_available() else "cpu")

# Load and sort images
image_files = sorted(
    f for f in os.listdir(IMAGE_DIR)
    if f.lower().endswith((".png", ".jpg", ".jpeg", ".bmp"))
)

if not image_files:
    raise RuntimeError("No images found")

# Take pages 0–40 only
image_files = image_files[:MAX_PAGES]
image_files = [os.path.join(IMAGE_DIR, f) for f in image_files]

print(f"Processing {len(image_files)} pages (0–40)")

# Load model
model = Qwen2VLForConditionalGeneration.from_pretrained(
    MODEL_NAME,
    dtype=torch.float16,
    device_map={"": 0},
    low_cpu_mem_usage=True
)

processor = AutoProcessor.from_pretrained(
    MODEL_NAME,
    use_fast=True
)

client = MinerUClient(
    backend="transformers",
    model=model,
    processor=processor
)

client.generation_kwargs = {
    "max_new_tokens": MAX_NEW_TOKENS,
    "do_sample": False
}

results = []

# Main loop
for idx, img_path in enumerate(image_files):
    page = os.path.basename(img_path)
    print(f"[{idx}/{len(image_files)}] Processing {page}")

    img = Image.open(img_path).convert("RGB")

    # Resize safely
    if max(img.size) > MAX_SIDE:
        scale = MAX_SIDE / max(img.size)
        img = img.resize(
            (int(img.width * scale), int(img.height * scale)),
            Image.LANCZOS
        )

    # Skip blank pages
    if img.convert("L").getextrema()[1] < 30:
        print("Blank page skipped")
        continue

    with torch.inference_mode():
        blocks = client.two_step_extract(img)

    results.append({
        "page": page,
        "blocks": blocks
    })

    del blocks, img
    torch.cuda.synchronize()
    torch.cuda.empty_cache()

# Write once at the end
with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print(f"Extraction finished. JSON saved to {OUTPUT_JSON}")
