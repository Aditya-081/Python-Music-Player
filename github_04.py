import tkinter as tk
from tkinter import filedialog
import pygame
import os
import random
from mutagen.mp3 import MP3

pygame.mixer.init()
 
root = tk.Tk()
root.title("Python Music Player")
root.geometry("700x500")
root.configure(bg="#1e1e1e")

playlist = []
current_song = 0
paused = False
repeat = False

# ----------------------------
# Functions
# ----------------------------

def add_music():
    global playlist

    files = filedialog.askopenfilenames(
        filetypes=[("MP3 Files", "*.mp3")]
    )

    for file in files:
        playlist.append(file)
        listbox.insert(tk.END, os.path.basename(file))


def play():
    global current_song

    if len(playlist) == 0:
        return

    current_song = listbox.curselection()[0] if listbox.curselection() else 0

    pygame.mixer.music.load(playlist[current_song])
    pygame.mixer.music.play()

    update_label()  


def pause():
    global paused

    if paused:
        pygame.mixer.music.unpause()
        paused = False
    else:
        pygame.mixer.music.pause()
        paused = True


def stop():
    pygame.mixer.music.stop()


def next_song():
    global current_song

    if len(playlist) == 0:
        return

    current_song += 1

    if current_song >= len(playlist):
        current_song = 0

    listbox.selection_clear(0, tk.END)
    listbox.selection_set(current_song)

    play()


def previous_song():
    global current_song

    if len(playlist) == 0:
        return

    current_song -= 1

    if current_song < 0:
        current_song = len(playlist) - 1

    listbox.selection_clear(0, tk.END)
    listbox.selection_set(current_song)

    play()


def shuffle():
    random.shuffle(playlist)

    listbox.delete(0, tk.END)

    for song in playlist:
        listbox.insert(tk.END, os.path.basename(song))


def change_volume(value):
    pygame.mixer.music.set_volume(float(value) / 100)


def update_label():
    if len(playlist) == 0:
        return

    song = os.path.basename(playlist[current_song])

    audio = MP3(playlist[current_song])
    length = int(audio.info.length)

    minutes = length // 60
    seconds = length % 60

    now_playing.config(
        text=f"Now Playing:\n{song}\n{minutes}:{seconds:02d}"
    )


# ----------------------------
# GUI
# ----------------------------

title = tk.Label(
    root,
    text="🎵 Python Music Player",
    font=("Arial", 22, "bold"),
    bg="#1e1e1e",
    fg="white",
)

title.pack(pady=10)

listbox = tk.Listbox(
    root,
    width=60,
    height=12,
    bg="#2e2e2e",
    fg="white",
)

listbox.pack(pady=10)

now_playing = tk.Label(
    root,
    text="No Song",
    bg="#1e1e1e",
    fg="cyan",
    font=("Arial", 12),
)

now_playing.pack()

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=20)

buttons = [
    ("Add", add_music),
    ("Play", play),
    ("Pause", pause),
    ("Stop", stop),
    ("Prev", previous_song),
    ("Next", next_song),
    ("Shuffle", shuffle),
]

for text, cmd in buttons:
    tk.Button(
        frame,
        text=text,
        command=cmd,
        width=10,
        bg="#3d3d3d",
        fg="white",
    ).pack(side=tk.LEFT, padx=5)

volume = tk.Scale(
    root,
    from_=0,
    to=100,
    orient=tk.HORIZONTAL,
    label="Volume",
    command=change_volume,
    bg="#1e1e1e",
    fg="white",
    highlightthickness=0,
)

volume.set(70)
volume.pack(fill="x", padx=40)

root.mainloop()


