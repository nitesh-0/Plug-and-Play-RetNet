

#code to create test_list.csv and train_list.csv files from the train_test_splits folder not from the actual video folder.
import os
from glob import glob

SPLIT_DIR = r"D:\Plug_and_Play_RetNet\HMDB\test_train_splits"
VIDEO_DIR = r"D:\Plug_and_Play_RetNet\HMDB\hmdb51_org"


# Step 1: Get all split files (only split1)
split_files = sorted(glob(os.path.join(SPLIT_DIR, "*_test_split1.txt")))

# Step 2: Build class name → label map
class_names = sorted([os.path.basename(f).split('_')[0] for f in split_files])
label_map = {cls: idx for idx, cls in enumerate(class_names)}

# Step 3: Build train and test lists
train_list = []
test_list = []

for split_file in split_files:
    class_name = os.path.basename(split_file).split('_')[0]
    label = label_map[class_name]
    
    with open(split_file, 'r') as f:
        for line in f:
            if line.strip() == "":
                continue
            video_name, split_id = line.strip().split()
            split_id = int(split_id)

            video_path = os.path.join(VIDEO_DIR, class_name, video_name)
            if split_id == 1:
                train_list.append((video_path, label))
            elif split_id == 2:
                test_list.append((video_path, label))
            # else: ignore split_id == 0

print(f"Train samples: {len(train_list)}")
print(f"Test samples: {len(test_list)}")


import csv
with open("train_list.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["video_path", "label"])
    writer.writerows(train_list)

with open("test_list.csv", "w", newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["video_path", "label"])
    writer.writerows(test_list)


#code to count the total number of train, test videos that are present in both video and train_list.csv and test_list.csv
train_count = 0
test_count = 0
ignored_count = 0
missing_files = 0

for split_file in split_files:
    class_name = os.path.basename(split_file).replace("_test_split1.txt", "")

    with open(split_file, 'r') as f:
        for line in f:
            if line.strip() == "":
                continue
            video_name, split_id = line.strip().split()
            split_id = int(split_id)

            video_path = os.path.join(VIDEO_DIR, class_name, video_name)

            if not os.path.exists(video_path):
                missing_files += 1
                if missing_files <= 10:  # Print only first 10 to inspect
                    print(f"❌ Missing: {video_path}")
                    if os.path.exists(os.path.dirname(video_path)):
                        print("✅ Folder exists. Here are some files:")
                        print(os.listdir(os.path.dirname(video_path))[:5])
                    else:
                        print("❌ Folder itself not found:", os.path.dirname(video_path))
                continue


            if split_id == 1:
                train_count += 1
            elif split_id == 2:
                test_count += 1
            elif split_id == 0:
                ignored_count += 1

print(f"\nTotal train videos:   {train_count}")
print(f"Total test videos:    {test_count}")
print(f"Total ignored videos: {ignored_count}")
print(f"Missing files:        {missing_files}")
