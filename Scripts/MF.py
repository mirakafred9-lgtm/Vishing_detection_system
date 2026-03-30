#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import customtkinter as ctk
from tkinter import filedialog
import threading
import yt_dlp
import os

# -----------------------------
# 🎨 UI Setup
# -----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("MF Video Downloader")
app.geometry("600x520")

# -----------------------------
# 📂 Select Folder
# -----------------------------
download_path = os.getcwd()

def choose_folder():
    global download_path
    folder = filedialog.askdirectory()
    if folder:
        download_path = folder
        path_label.configure(text=f"Save to: {folder}")

# -----------------------------
# ⬇️ Download Function
# -----------------------------
def download_video():
    url = url_entry.get()
    quality = quality_option.get()

    if not url:
        app.after(0, lambda: status_label.configure(text="❌ Enter a URL"))
        return

    def progress_hook(d):
        if d['status'] == 'downloading':
            percent = d.get('_percent_str', '0%').replace('%', '')
            try:
                progress = float(percent) / 100
                app.after(0, lambda: progress_bar.set(progress))
                app.after(0, lambda: status_label.configure(text=f"Downloading... {percent}%"))
            except:
                pass

        elif d['status'] == 'finished':
            app.after(0, lambda: progress_bar.set(1))
            app.after(0, lambda: status_label.configure(text="✅ Download complete"))

    # Quality options
    if quality == "Best":
        ydl_format = "best"
    elif quality == "1080p":
        ydl_format = "bestvideo[height<=1080]+bestaudio/best"
    elif quality == "720p":
        ydl_format = "bestvideo[height<=720]+bestaudio/best"
    elif quality == "480p":
        ydl_format = "bestvideo[height<=480]+bestaudio/best"
    elif quality == "Audio (MP3)":
        ydl_format = "bestaudio"
    else:
        ydl_format = "best"

    ydl_opts = {
        'format': ydl_format,
        'outtmpl': f"{download_path}/%(title)s.%(ext)s",
        'progress_hooks': [progress_hook],
        'noplaylist': True,
        'quiet': True
    }

    if quality == "Audio (MP3)":
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }]

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        app.after(0, lambda: status_label.configure(text=f"❌ Error: {str(e)}"))

def start_download():
    threading.Thread(target=download_video, daemon=True).start()

# -----------------------------
# 🧩 UI Components
# -----------------------------

title_label = ctk.CTkLabel(app, text="🎬 MF Video Downloader", font=("Arial", 20))
title_label.pack(pady=15)

url_entry = ctk.CTkEntry(app, width=500, placeholder_text="Paste video URL here...")
url_entry.pack(pady=10)

quality_option = ctk.CTkOptionMenu(
    app,
    values=["Best", "1080p", "720p", "480p", "Audio (MP3)"]
)
quality_option.set("Best")
quality_option.pack(pady=10)

folder_button = ctk.CTkButton(app, text="📁 Choose Download Folder", command=choose_folder)
folder_button.pack(pady=10)

path_label = ctk.CTkLabel(app, text=f"Save to: {download_path}")
path_label.pack(pady=5)

download_button = ctk.CTkButton(app, text="⬇️ Download", command=start_download)
download_button.pack(pady=20)

progress_bar = ctk.CTkProgressBar(app, width=400)
progress_bar.set(0)
progress_bar.pack(pady=10)

status_label = ctk.CTkLabel(app, text="Ready")
status_label.pack(pady=10)

footer = ctk.CTkLabel(app, text="© Fred | All Rights Reserved", font=("Arial", 10))
footer.pack(side="bottom", pady=10)

# -----------------------------
# ▶️ Run App
# -----------------------------
app.mainloop()


# In[ ]:




