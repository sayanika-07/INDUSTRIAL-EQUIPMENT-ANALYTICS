import os
import cv2
import pandas as pd

# 🚨 APNA RASTA (PATH) YAHAN SET KAREIN:
# Agar aapka folder D: drive mein hai, toh yahan "D:/curation_dataset/" likhein.
# Agar kisi aur drive mein hai, toh bas drive ka letter badal dein (jaise "E:/curation_dataset/").
INPUT_FOLDER = r"C:\Users\SHIBAM\Documents\curation_dataset"
OUTPUT_FOLDER = r"c:\Users\SHIBAM\Documents\clean_images"
VALID_TOOLS = [
    "compressor", "grinder", "axe", "valve", "bearing", "caulking", "chisel", "clamp",
    "mixer", "earmuffs", "trowel", "crowbar", "caliper", "wrench", "drill", "ear plugs",
    "cord", "spring", "file", "extinguisher", "first aid", "flashlight", "float"
]

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

report_data = []
total_processed = 0
saved_count = 0

print("🚀 Starting Mega Dataset Auto-Category Sanitizer...")
print(f"Reading directly from: {INPUT_FOLDER} ⏳")
print("-" * 60)

# Check karna ki rasta sahi hai ya nahi
if not os.path.exists(INPUT_FOLDER):
    print(f"❌ ERROR: Mujhe '{INPUT_FOLDER}' rasta nahi mila! Please check kijiye ki aapka folder kis Local Disk (C:, D:, ya E:) drive mein hai.")
else:
    for root, dirs, files in os.walk(INPUT_FOLDER):
        # Agar code khud clean_images folder ke andar chala jaye toh use skip karne ke liye
        if "clean_images" in root:
            continue
            
        for file_name in files:
            if file_name.startswith('.'):
                continue
                
            input_path = os.path.join(root, file_name)
            total_processed += 1
            
            if total_processed % 500 == 0:
                print(f"🔄 Scanned {total_processed} images so far...")

            # 1. Image Quality Check
            img = cv2.imread(input_path)
            if img is None:
                report_data.append({"File_Name": file_name, "Status": "Deleted (Corrupt)"})
                continue
                
            height, width, _ = img.shape
            if width < 300 or height < 300:
                report_data.append({"File_Name": file_name, "Status": "Deleted (Low Res)"})
                continue

            # 2. Smart Folder Detection (Subfolder ya filename se naam pakadna)
            detected_category = "Unclassified_Tools"
            combined_text = (file_name + " " + root).lower()
            
            for tool in VALID_TOOLS:
                if tool in combined_text:
                    detected_category = tool.replace(" ", "_").capitalize()
                    break
            
            # 3. Create Folder and Save
            category_folder_path = os.path.join(OUTPUT_FOLDER, detected_category)
            os.makedirs(category_folder_path, exist_ok=True)
            
            new_file_name = f"{detected_category}_{saved_count}.jpg"
            output_path = os.path.join(category_folder_path, new_file_name)
            
            cv2.imwrite(output_path, img)
            saved_count += 1
            report_data.append({"File_Name": file_name, "Category": detected_category, "Status": "Saved"})

    print("-" * 60)
    print("📊 PROUD PROJECT UPDATE: AUTO-CURATION COMPLETE!")
    print(f"Total Scanned: {total_processed} | Successfully Sorted & Cleaned: {saved_count}")
    print(f"Check your '{OUTPUT_FOLDER}' folder on your drive. Magic happened! ✨")

    # Save report
    df = pd.DataFrame(report_data)
    df.to_csv("sanitizer_report.csv", index=False)