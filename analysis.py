import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------
# Setup
# -------------------------
INPUT_FILE = "youtube_trending.csv"
OUT_DIR = "outputs"
os.makedirs(OUT_DIR, exist_ok=True)

# -------------------------
# Load Dataset
# -------------------------
df = pd.read_csv(INPUT_FILE, encoding="latin1")

print("Loaded:", df.shape)

# -------------------------
# Clean Useful Columns
# -------------------------
df['views'] = pd.to_numeric(df['views'], errors='coerce').fillna(0).astype(int)
df['likes'] = pd.to_numeric(df['likes'], errors='coerce').fillna(0).astype(int)
df['dislikes'] = pd.to_numeric(df['dislikes'], errors='coerce').fillna(0).astype(int)

df['like_ratio'] = df['likes'] / (df['likes'] + df['dislikes'] + 1)

# -------------------------
# Top Categories
# -------------------------
cat_count = df['category_id'].value_counts()
cat_count.to_csv(f"{OUT_DIR}/category_counts.csv")

plt.figure(figsize=(10,6))
cat_count.head(10).plot(kind='bar')
plt.title("Top Categories by Count")
plt.xlabel("Category ID")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/category_bar.png")
plt.close()

# -------------------------
# Top Videos by Views
# -------------------------
top_videos = df.sort_values("views", ascending=False).head(20)
top_videos.to_csv(f"{OUT_DIR}/top_videos.csv", index=False)

# -------------------------
# Tags Frequency
# -------------------------
df['tags'] = df['tags'].astype(str)
all_tags = df['tags'].str.split("|").explode().str.lower().str.strip()
tag_counts = all_tags.value_counts().head(50)
tag_counts.to_csv(f"{OUT_DIR}/top_tags.csv")

plt.figure(figsize=(10,6))
tag_counts.head(15).plot(kind='bar')
plt.title("Top Tags")
plt.xlabel("Tag")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/top_tags.png")
plt.close()

# -------------------------
# Publish Hour Analysis
# -------------------------
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['hour'] = df['publish_time'].dt.hour

hour_count = df['hour'].value_counts().sort_index()
hour_count.to_csv(f"{OUT_DIR}/publish_hour_stats.csv")

plt.figure(figsize=(10,6))
hour_count.plot(marker='o')
plt.title("Trending Videos by Publish Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Count")
plt.grid(True)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/publish_hour_trend.png")
plt.close()

print("Analysis complete! Check the outputs folder.")


# ===========================================================
#               TKINTER DASHBOARD SECTION (ADDED)
# ===========================================================

import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ---------- Load Saved Figures ----------
from matplotlib.figure import Figure
import matplotlib.image as mpimg

# Create Tkinter Window
root = tk.Tk()
root.title("YouTube Trending Data Analysis - Dashboard")
root.geometry("900x700")

# Create Tab Controller
tabs = ttk.Notebook(root)
tabs.pack(expand=1, fill="both")

# Create Tabs
tab1 = ttk.Frame(tabs)
tab2 = ttk.Frame(tabs)
tab3 = ttk.Frame(tabs)

tabs.add(tab1, text="Top Categories")
tabs.add(tab2, text="Top Tags")
tabs.add(tab3, text="Publish Hour Trend")

# -------------------------
# Helper to Load and Display Images
# -------------------------
def display_image(img_path, frame):
    img = mpimg.imread(img_path)
    fig = Figure(figsize=(7, 5), dpi=100)
    ax = fig.add_subplot(111)
    ax.imshow(img)
    ax.axis("off")
    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)

# Display the saved plots in each tab
display_image(f"{OUT_DIR}/category_bar.png", tab1)
display_image(f"{OUT_DIR}/top_tags.png", tab2)
display_image(f"{OUT_DIR}/publish_hour_trend.png", tab3)

# Run Dashboard
root.mainloop()
