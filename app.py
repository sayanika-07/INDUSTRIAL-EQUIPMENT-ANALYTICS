import streamlit as st
import os
import random
from PIL import Image

st.set_page_config(page_title="AI Data Curation Dashboard", layout="wide")
st.title("🛠️ INDUSTRIAL EQUIPMENT ANALYTICS")
st.subheader("Cureted Dataset")

CLEAN_FOLDER = r"C:\Users\SHIBAM\Documents\clean_images"

if os.path.exists(CLEAN_FOLDER):
    categories = []
    counts = []
    total_cleaned = 0
    folder_dict = {}
    
    for folder in os.listdir(CLEAN_FOLDER):
        folder_path = os.path.join(CLEAN_FOLDER, folder)
        if os.path.isdir(folder_path):
            images = [f for f in os.listdir(folder_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
            img_count = len(images)
            if img_count > 0:
                categories.append(folder)
                counts.append(img_count)
                total_cleaned += img_count
                folder_dict[folder] = [os.path.join(folder_path, im) for im in images]

    col1, col2 = st.columns(2)
    col1.metric("Pipeline Status", "Technical Dashboard")
    col2.metric("Total Cleaned Images", total_cleaned)
    
    st.write("---")
    st.subheader("📊 Category-wise Distribution Graph")
    
    # Sundar Bar Chart dikhana
    chart_data = dict(zip(categories, counts))
    st.bar_chart(chart_data)
    
    st.write("---")
    st.subheader("🖼️ Cleaned Dataset Live Preview")
    
    selected_category = st.selectbox("Select a Category to view sample images:", categories)
    
    if selected_category in folder_dict:
        st.write(f"Showing sample images from **{selected_category}** folder:")
        sample_paths = random.sample(folder_dict[selected_category], min(4, len(folder_dict[selected_category])))
        
        img_cols = st.columns(4)
        for idx, img_path in enumerate(sample_paths):
            try:
                img = Image.open(img_path)
                img_cols[idx].image(img, use_column_width=True, caption=f"Sample {idx+1}")
            except:
                pass
    
    st.write("---")
    st.subheader("📁 Cleaned Categories Overview")
    for cat, cnt in zip(categories, counts):
        st.write(f"📂 **{cat}**: {cnt} optimized images ready for AI Training.")
else:
    st.error("Cleaned images folder nahi mila. Please check path.")