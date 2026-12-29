import yt_dlp
import librosa
import dearpygui.dearpygui as dpg
import os
from pathlib import Path

def download_video(url, output_path):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_path.replace(".wav", ""),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
            'preferredquality': '192',
        }],
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    y, sr = librosa.load(output_path)
    tempo = librosa.beat.beat_track(y=y, sr=sr)
    return tempo[0]

dpg.create_context()

with dpg.window(label="samplifier", width=400, height=200):
    dpg.add_text("samplifier. fuck yeah")

    def on_button_click():
        url_value = dpg.get_value(url)
        output_path = f"/Users/finley/Documents/AGH/samplifier/{dpg.get_value(filename)}.wav"
        tempo = download_video(url_value, output_path)
        tempo = int(tempo[0])
        file_path = Path(output_path)
        new_path = file_path.with_name(f"{tempo}_{file_path.name}")
        file_path.rename(new_path)
        parent = dpg.get_item_parent(url)
        dpg.add_text(f"estimated bpm: {tempo}", parent=parent)

    url = dpg.add_input_text(label="url goes here")
    filename = dpg.add_input_text(label="filename")
    dpg.add_button(label="download", callback=on_button_click)

dpg.create_viewport(title="samplifier", width=400, height=200)

dpg.setup_dearpygui()
dpg.show_viewport()
dpg.start_dearpygui()

dpg.destroy_context()