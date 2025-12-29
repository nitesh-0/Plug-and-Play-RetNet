import os
import torch
import torchvision.transforms as transforms
from PIL import Image
from glob import glob

# ===== CONFIG =====
FRAMES_DIR = r"D:\Plug_and_Play_RetNet-2\Dataset\HMDB\frames_split"
OUTPUT_DIR = r"D:\Plug_and_Play_RetNet-2\Dataset\HMDB\tensors"
SPLITS = ["train", "test"]
FRAME_COUNT = 16
IMAGE_SIZE = 224  # Resize to 224x224
# ===================

# Image preprocessing
transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),  # Converts HxW to CxHxW and scales to [0,1]
    transforms.Normalize(mean=[0.485, 0.456, 0.406],  # ImageNet mean
                         std=[0.229, 0.224, 0.225])   # ImageNet std
])

def load_video_tensor_from_frames(frame_folder):
    frame_paths = sorted(glob(os.path.join(frame_folder, "*.jpg")))
    if len(frame_paths) == 0:
        return None

    frames = []
    for path in frame_paths[:FRAME_COUNT]:
        img = Image.open(path).convert("RGB")
        tensor = transform(img)
        frames.append(tensor)

    while len(frames) < FRAME_COUNT:
        frames.append(frames[-1].clone())  # Repeat last frame

    return torch.stack(frames)  # Shape: [T, C, H, W]

# Process and save tensors
for split in SPLITS:
    split_path = os.path.join(FRAMES_DIR, split)
    for class_name in os.listdir(split_path):
        class_dir = os.path.join(split_path, class_name)
        if not os.path.isdir(class_dir):
            continue

        for video_name in os.listdir(class_dir):
            video_path = os.path.join(class_dir, video_name)
            save_dir = os.path.join(OUTPUT_DIR, split, class_name)
            save_path = os.path.join(save_dir, f"{video_name}.pt")

            if os.path.exists(save_path):  # Already done
                continue

            os.makedirs(save_dir, exist_ok=True)
            tensor = load_video_tensor_from_frames(video_path)

            if tensor is None:
                print(f"⚠️ Skipped empty folder: {video_path}")
                continue

            torch.save(tensor, save_path)
            print(f"✅ Saved tensor: {save_path}")
