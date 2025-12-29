import os

root_dir = r"D:\Plug_and_Play_RetNet-2\Dataset\HMDB\extracted_frames"

# Characters to replace and their safe substitutes
replacements = {
    "#": "qqq",
    "&": "qqq",
    ";": "qqq",
    "(": "qqq",
    ")": "qqq",
    "]": "qqq",
    "[": "qqq"
}

for split in ["train", "test"]:
    split_dir = os.path.join(root_dir, split)

    for class_name in os.listdir(split_dir):
        class_dir = os.path.join(split_dir, class_name)

        if not os.path.isdir(class_dir):
            continue

        for filename in os.listdir(class_dir):
            old_path = os.path.join(class_dir, filename)

            new_filename = filename
            for char, repl in replacements.items():
                new_filename = new_filename.replace(char, repl)

            new_path = os.path.join(class_dir, new_filename)

            if old_path != new_path:
                os.rename(old_path, new_path)
                print(f"✅ Renamed: {filename} → {new_filename}")
