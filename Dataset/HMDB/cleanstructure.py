# import os
# import shutil

# ROOT = r"D:\Plug_and_Play_RetNet\HMDB\hmdb51_org"

# for class_name in os.listdir(ROOT):
#     class_path = os.path.join(ROOT, class_name)
#     inner_path = os.path.join(class_path, class_name)

#     # Check if the inner redundant folder exists
#     if os.path.isdir(inner_path):
#         print(f"Fixing folder: {inner_path}")
#         for file in os.listdir(inner_path):
#             src = os.path.join(inner_path, file)
#             dst = os.path.join(class_path, file)

#             # Move .avi files up one level
#             if file.endswith(".avi"):
#                 shutil.move(src, dst)

#         # Remove the now-empty inner folder
#         os.rmdir(inner_path)

# print("✅ Folder structure cleaned successfully.")


import os
from glob import glob

SPLIT_DIR = r"D:\Plug_and_Play_RetNet\HMDB\test_train_splits"
VIDEO_DIR = r"D:\Plug_and_Play_RetNet\HMDB\hmdb51_org"

total_videos = 0
for cls in os.listdir(VIDEO_DIR):
    cls_path = os.path.join(VIDEO_DIR, cls)
    if os.path.isdir(cls_path):
        total_videos += len([f for f in os.listdir(cls_path) if f.endswith(".avi")])

print("Total videos in your dataset:", total_videos)

