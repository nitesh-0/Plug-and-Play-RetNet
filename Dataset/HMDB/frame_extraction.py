import os
import cv2
import csv
import numpy as np

# ====== CONFIG ======
CSV_FILES = {
    "train": "train_list.csv",
    "test": "test_list.csv"
}

FRAME_COUNT = 32  # Fixed number of frames per video
OUTPUT_DIR = r"D:\Plug_and_Play_RetNet-2\Dataset\HMDB\extracted_frames"

# ====================

def uniform_sample_indices(total_frames, desired_frames):
    if total_frames >= desired_frames:
        return np.linspace(0, total_frames - 1, desired_frames, dtype=int)
    else:
        # If fewer frames than desired, repeat last frame index
        return list(range(total_frames)) + [total_frames - 1] * (desired_frames - total_frames)

def extract_frames(video_path, save_dir):
    if not os.path.isfile(video_path):
        print(f"⚠️ File not found: {video_path}")
        return

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"⚠️ Failed to open video: {video_path}")
        return

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total_frames == 0:
        print(f"⚠️ Video has zero frames: {video_path}")
        cap.release()
        return

    indices = uniform_sample_indices(total_frames, FRAME_COUNT)
    frame_id = 0
    saved = 0
    last_frame = None

    os.makedirs(save_dir, exist_ok=True)

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_id in indices:
            idx = np.where(indices == frame_id)[0]
            idx = idx[0] if len(idx) > 0 else saved
            out_path = os.path.join(save_dir, f"frame_{idx+1:04d}.jpg")
            cv2.imwrite(out_path, frame)
            saved += 1
            last_frame = frame

        frame_id += 1

    # Pad if fewer frames saved by repeating last valid frame
    while saved < FRAME_COUNT and last_frame is not None:
        out_path = os.path.join(save_dir, f"frame_{saved+1:04d}.jpg")
        cv2.imwrite(out_path, last_frame)
        saved += 1

    cap.release()


# ====== PROCESSING LOOP ======

for split in CSV_FILES:
    with open(CSV_FILES[split], "r", newline='') as f:
        # Assuming CSV has columns: video_path,label
        reader = csv.DictReader(f)
        for row in reader:
            video_path = row["video_path"]
            label = row.get("label", "unknown")
            class_name = os.path.basename(os.path.dirname(video_path))
            video_name = os.path.splitext(os.path.basename(video_path))[0]
            save_path = os.path.join(OUTPUT_DIR, split, class_name, video_name)

            # Skip if already processed enough frames
            if os.path.exists(save_path) and len(os.listdir(save_path)) >= FRAME_COUNT:
                continue

            try:
                extract_frames(video_path, save_path)
                print(f"✅ Extracted frames: {video_name}")
            except Exception as e:
                print(f"❌ Failed: {video_name}, error: {e}")
