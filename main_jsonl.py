import os
import json
import torch
from PIL import Image
from transformers import AutoProcessor, Qwen2VLForConditionalGeneration
from mineru_vl_utils import MinerUClient

IMAGE_DIR = r"C:\Users\LEGION\project mis\project\table_vector\output_images"
OUTPUT_JSON = "mineru_combined.jsonl"
MODEL_NAME = "opendatalab/MinerU2.5-2509-1.2B"

MAX_SIDE = 1400
MAX_NEW_TOKENS = 256
MAX_PAGES = 40   # HARD STOP HERE

print("Using device:", "cuda" if torch.cuda.is_available() else "cpu")

image_files = sorted(
    f for f in os.listdir(IMAGE_DIR)
    if f.lower().endswith((".png", ".jpg", ".jpeg", ".bmp"))
)

image_files = [os.path.join(IMAGE_DIR, f) for f in image_files]

# Resume support
processed = set()
if os.path.exists(OUTPUT_JSON):
    with open(OUTPUT_JSON, "r", encoding="utf-8") as f:
        for line in f:
            try:
                processed.add(json.loads(line)["page"])
            except Exception:
                pass

model = Qwen2VLForConditionalGeneration.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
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

processed_count = 0

for idx, img_path in enumerate(image_files, start=1):
    page = os.path.basename(img_path)

    if page in processed:
        continue

    print(f"[{idx}/{len(image_files)}] Processing {page}")

    img = Image.open(img_path).convert("RGB")

    if max(img.size) > MAX_SIDE:
        scale = MAX_SIDE / max(img.size)
        img = img.resize(
            (int(img.width * scale), int(img.height * scale)),
            Image.LANCZOS
        )

    if img.convert("L").getextrema()[1] < 30:
        continue

    with torch.inference_mode():
        blocks = client.two_step_extract(img)

    record = {"page": page, "blocks": blocks}

    with open(OUTPUT_JSON, "a", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False)
        f.write("\n")
        f.flush()

    processed_count += 1

    del blocks, img
    torch.cuda.synchronize()
    torch.cuda.empty_cache()

    # -------- HARD STOP --------
    if processed_count >= MAX_PAGES:
        print(f"Hard stop reached after {processed_count} pages")
        break
    # ---------------------------

print("Extraction finished (limited run)")
