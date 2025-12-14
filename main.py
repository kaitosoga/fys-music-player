# Certain function originally included in this file have been omitted due to legal
# considerations. They involved mechanisms for fetching music in ways that are
# only lawful under specific national laws and circumstances. Because
# publishing such code may be illegal in many jurisdictions, this file does
# not contain the full implementation.

import tkinter as tk
from tkinter import ttk, END
import pygame
import json
import os
import sys
from googleapiclient.discovery import build
import requests
import subprocess
import time
from pythumb import Thumbnail
import shutil
import re
import threading
import difflib
from concurrent.futures import ThreadPoolExecutor
import customtkinter as ctk
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options
import random as ra
from PIL import Image, ImageTk
import evdev
from evdev import InputDevice, categorize, ecodes
from lyrics_scrape import get_lyrics

DEVICE_PATH0 = "/dev/input/event3"
DEVICE_PATH1 = "/dev/input/event21"

def remove_lyrics(st):

    st = st.replace("", "")

    st = st.replace("[lyrics]", "")
    st = st.replace("[lyrics video]", "")
    st = st.replace("[official lyrics]", "")
    st = st.replace("[official lyrics video]", "")
    st = st.replace("[official lyric video]", "")
    st = st.replace("[official music video]", "")
    st = st.replace("[official music video]", "")
    st = st.replace("(lyrics)", "")
    st = st.replace("(lyrics video)", "")
    st = st.replace("(official lyrics)", "")
    st = st.replace("(official lyrics video)", "")
    st = st.replace("(official lyric video)", "")
    st = st.replace("(official music video)", "")
    st = st.replace("(official music video)", "")
    st = st.replace("<lyrics>", "")
    st = st.replace("<lyrics video>", "")
    st = st.replace("<official lyrics>", "")
    st = st.replace("<official lyrics video>", "")
    st = st.replace("<official lyric video>", "")
    st = st.replace("| lyrics", "")
    st = st.replace("| lyrics video", "")
    st = st.replace("| official lyrics", "")
    st = st.replace("| official lyrics video", "")
    st = st.replace("| official lyric video", "")
    st = st.replace("| official music video", "")
    st = st.replace("| official music video", "")
    st = st.replace("lyrics", "")
    st = st.replace("lyrics video", "")
    st = st.replace("official lyrics", "")
    st = st.replace("official lyrics video", "")
    st = st.replace("official lyric video", "")
    st = st.replace("official music video", "")
    st = st.replace("official music video", "")

    st = st.replace("[Lyrics]", "")
    st = st.replace("[Lyrics Video]", "")
    st = st.replace("[Official Lyrics]", "")
    st = st.replace("[Official Lyrics Video]", "")
    st = st.replace("[Official Lyric Video]", "")
    st = st.replace("[Official Music Video]", "")
    st = st.replace("[Official Music Video]", "")
    st = st.replace("(Lyrics)", "")
    st = st.replace("(Lyrics Video)", "")
    st = st.replace("(Official Lyrics)", "")
    st = st.replace("(Official Lyrics Video)", "")
    st = st.replace("(Official Lyric Video)", "")
    st = st.replace("(Official Music Video)", "")
    st = st.replace("(Official Music Video)", "")
    st = st.replace("<Lyrics>", "")
    st = st.replace("<Lyrics Video>", "")
    st = st.replace("<Official Lyrics>", "")
    st = st.replace("<Official Lyrics Video>", "")
    st = st.replace("<Official Lyric Video>", "")
    st = st.replace("<Official Music Video>", "")
    st = st.replace("<Official Music Video>", "")
    st = st.replace("| Lyrics", "")
    st = st.replace("| Lyrics Video", "")
    st = st.replace("| Official Lyrics", "")
    st = st.replace("| Official Lyrics Video", "")
    st = st.replace("| Official Lyric Video", "")
    st = st.replace("| Official Music Video", "")
    st = st.replace("| Official Music Video", "")
    st = st.replace("Lyrics", "")
    st = st.replace("Lyrics Video", "")
    st = st.replace("Official Lyrics", "")
    st = st.replace("Official Lyrics Video", "")
    st = st.replace("Official Lyric Video", "")
    st = st.replace("Official Music Video", "")
    st = st.replace("Official Music Video", "")

    st = st.replace("[lyric]", "")
    st = st.replace("[lyric video]", "")
    st = st.replace("[official lyric]", "")
    st = st.replace("[official lyric video]", "")
    st = st.replace("[official lyric video]", "")
    st = st.replace("[official music video]", "")
    st = st.replace("[official music video]", "")
    st = st.replace("(lyric)", "")
    st = st.replace("(lyric video)", "")
    st = st.replace("(official lyric)", "")
    st = st.replace("(official lyric video)", "")
    st = st.replace("(official lyric video)", "")
    st = st.replace("(official music video)", "")
    st = st.replace("(official music video)", "")
    st = st.replace("<lyric>", "")
    st = st.replace("<lyric video>", "")
    st = st.replace("<official lyric>", "")
    st = st.replace("<official lyric video>", "")
    st = st.replace("<official lyric video>", "")
    st = st.replace("<official music video>", "")
    st = st.replace("<official music video>", "")
    st = st.replace("| lyric", "")
    st = st.replace("| lyric video", "")
    st = st.replace("| official lyric", "")
    st = st.replace("| official lyric video", "")
    st = st.replace("| official lyric video", "")
    st = st.replace("| official music video", "")
    st = st.replace("| official music video", "")
    st = st.replace("lyric", "")
    st = st.replace("lyric video", "")
    st = st.replace("official lyric", "")
    st = st.replace("official lyric video", "")
    st = st.replace("official lyric video", "")
    st = st.replace("official music video", "")
    st = st.replace("official music video", "")

    st = st.replace("[Lyric]", "")
    st = st.replace("[Lyric Video]", "")
    st = st.replace("[Official Lyric]", "")
    st = st.replace("[Official Lyric Video]", "")
    st = st.replace("[Official Lyric Video]", "")
    st = st.replace("[Official Music Video]", "")
    st = st.replace("[Official Music Video]", "")
    st = st.replace("(Lyric)", "")
    st = st.replace("(Lyric Video)", "")
    st = st.replace("(Official Lyric)", "")
    st = st.replace("(Official Lyric Video)", "")
    st = st.replace("(Official Lyric Video)", "")
    st = st.replace("(Official Music Video)", "")
    st = st.replace("(Official Music Video)", "")
    st = st.replace("<Lyric>", "")
    st = st.replace("<Lyric Video>", "")
    st = st.replace("<Official Lyric>", "")
    st = st.replace("<Official Lyric Video>", "")
    st = st.replace("<Official Lyric Video>", "")
    st = st.replace("<Official Music Video>", "")
    st = st.replace("<Official Music Video>", "")
    st = st.replace("| Lyric", "")
    st = st.replace("| Lyric Video", "")
    st = st.replace("| Official Lyric", "")
    st = st.replace("| Official Lyric Video", "")
    st = st.replace("| Official Lyric Video", "")
    st = st.replace("| Official Music Video", "")
    st = st.replace("| Official Music Video", "")
    st = st.replace("Lyric", "")
    st = st.replace("Lyric Video", "")
    st = st.replace("Official Lyric", "")
    st = st.replace("Official Lyric Video", "")
    st = st.replace("Official Lyric Video", "")
    st = st.replace("Official Music Video", "")
    st = st.replace("Official Music Video", "")

    st = st.replace("[LYRICS]", "")
    st = st.replace("[LYRICS VIDEO]", "")
    st = st.replace("[OFFICIAL LYRICS]", "")
    st = st.replace("[OFFICIAL LYRICS VIDEO]", "")
    st = st.replace("[OFFICIAL LYRIC VIDEO]", "")
    st = st.replace("[OFFICIAL MUSIC VIDEO]", "")
    st = st.replace("[OFFICIAL MUSIC VIDEO]", "")
    st = st.replace("(LYRICS)", "")
    st = st.replace("(LYRICS VIDEO)", "")
    st = st.replace("(OFFICIAL LYRICS)", "")
    st = st.replace("(OFFICIAL LYRICS VIDEO)", "")
    st = st.replace("(OFFICIAL LYRIC VIDEO)", "")
    st = st.replace("(OFFICIAL MUSIC VIDEO)", "")
    st = st.replace("(OFFICIAL MUSIC VIDEO)", "")
    st = st.replace("<LYRICS>", "")
    st = st.replace("<LYRICS VIDEO>", "")
    st = st.replace("<OFFICIAL LYRICS>", "")
    st = st.replace("<OFFICIAL LYRICS VIDEO>", "")
    st = st.replace("<OFFICIAL LYRIC VIDEO>", "")
    st = st.replace("<OFFICIAL MUSIC VIDEO>", "")
    st = st.replace("<OFFICIAL MUSIC VIDEO>", "")
    st = st.replace("| LYRICS", "")
    st = st.replace("| LYRICS VIDEO", "")
    st = st.replace("| OFFICIAL LYRICS", "")
    st = st.replace("| OFFICIAL LYRICS VIDEO", "")
    st = st.replace("| OFFICIAL LYRIC VIDEO", "")
    st = st.replace("| OFFICIAL MUSIC VIDEO", "")
    st = st.replace("| OFFICIAL MUSIC VIDEO", "")
    st = st.replace("LYRICS", "")
    st = st.replace("LYRICS VIDEO", "")
    st = st.replace("OFFICIAL LYRICS", "")
    st = st.replace("OFFICIAL LYRICS VIDEO", "")
    st = st.replace("OFFICIAL LYRIC VIDEO", "")
    st = st.replace("OFFICIAL MUSIC VIDEO", "")
    st = st.replace("OFFICIAL MUSIC VIDEO", "")

    st = st.replace("[LYRIC]", "")
    st = st.replace("[LYRIC VIDEO]", "")
    st = st.replace("[OFFICIAL LYRIC]", "")
    st = st.replace("[OFFICIAL LYRIC VIDEO]", "")
    st = st.replace("[OFFICIAL LYRIC VIDEO]", "")
    st = st.replace("[OFFICIAL MUSIC VIDEO]", "")
    st = st.replace("[OFFICIAL MUSIC VIDEO]", "")
    st = st.replace("(LYRIC)", "")
    st = st.replace("(LYRIC VIDEO)", "")
    st = st.replace("(OFFICIAL LYRIC)", "")
    st = st.replace("(OFFICIAL LYRIC VIDEO)", "")
    st = st.replace("(OFFICIAL LYRIC VIDEO)", "")
    st = st.replace("(OFFICIAL MUSIC VIDEO)", "")
    st = st.replace("(OFFICIAL MUSIC VIDEO)", "")
    st = st.replace("<LYRIC>", "")
    st = st.replace("<LYRIC VIDEO>", "")
    st = st.replace("<OFFICIAL LYRIC>", "")
    st = st.replace("<OFFICIAL LYRIC VIDEO>", "")
    st = st.replace("<OFFICIAL LYRIC VIDEO>", "")
    st = st.replace("<OFFICIAL MUSIC VIDEO>", "")
    st = st.replace("<OFFICIAL MUSIC VIDEO>", "")
    st = st.replace("| LYRIC", "")
    st = st.replace("| LYRIC VIDEO", "")
    st = st.replace("| OFFICIAL LYRIC", "")
    st = st.replace("| OFFICIAL LYRIC VIDEO", "")
    st = st.replace("| OFFICIAL LYRIC VIDEO", "")
    st = st.replace("| OFFICIAL MUSIC VIDEO", "")
    st = st.replace("| OFFICIAL MUSIC VIDEO", "")
    st = st.replace("LYRIC", "")
    st = st.replace("LYRIC VIDEO", "")
    st = st.replace("OFFICIAL LYRIC", "")
    st = st.replace("OFFICIAL LYRIC VIDEO", "")
    st = st.replace("OFFICIAL LYRIC VIDEO", "")
    st = st.replace("OFFICIAL MUSIC VIDEO", "")
    st = st.replace("OFFICIAL MUSIC VIDEO", "")
    st = st.replace("  ", " ")

    return st

def resource_path(relative_path):
    """ Get the absolute path to a resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def find_most_similar_entry(target_name, playlist):
    playlist_filenames = [os.path.basename(entry[0]) for entry in playlist]
    closest_match = difflib.get_close_matches(target_name, playlist_filenames, n=1)
    if closest_match:
        match_index = playlist_filenames.index(closest_match[0])
        return playlist[match_index]
    return None

def init_audio_into_folder(folderpath):
    service = Service(executable_path='/some/path/FYS_APP/geckodriver')
    options = webdriver.FirefoxOptions()
    options.add_argument("--headless")
    options.set_preference("browser.download.folderList", 2)
    options.set_preference("browser.download.dir", resource_path(folderpath))
    options.set_preference("browser.helperApps.neverAsk.saveToDisk", "application/pdf")
    options.set_preference("privacy.resistFingerprinting", True)
    options.set_preference("privacy.trackingprotection.enabled", True)

    driver = webdriver.Firefox(service=service, options=options)
    driver.get("https://www.y2mate.nu")

    return driver


def get_audio_into_folder(driver, url_inp):
    #omitted
    pass


def find_most_similar_file(target_path, directory):
    target_name = os.path.basename(target_path)
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    #Find the closest matching file name
    closest_match = difflib.get_close_matches(target_name, files, n=1)
    return closest_match[0] if closest_match else None

def sanitize_path_string(input_string: str, replacement: str = "_") -> str:
    """
    Sanitizes a string for use in file paths by removing or replacing invalid characters.
    
    :param input_string: The original string to sanitize.
    :param replacement: The string to replace invalid characters with.
    :return: A sanitized string safe for use in file paths.
    """
    #Define a regex pattern for invalid characters
    invalid_chars = r'[<>:"/\\|?*\x00-\x1F]'
    #Replace invalid characters with the replacement string
    sanitized = re.sub(invalid_chars, replacement, input_string)
    #Windows reserved names (e.g., CON, PRN) are case insensitive
    reserved_names = {
        "CON", "PRN", "AUX", "NUL", "COM1", "COM2", "COM3", "COM4", 
        "COM5", "COM6", "COM7", "COM8", "COM9", "LPT1", "LPT2", 
        "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9"
    }
    if sanitized.upper() in reserved_names:
        sanitized += "_"
    return sanitized.strip()


API_KEY = "******"  #Replace with API
YOUTUBE_API_SERVICE_NAME = "youtube"
YOUTUBE_API_VERSION = "v3"
SEARCH_RESULTS_LIMIT = 30
youtube = build(YOUTUBE_API_SERVICE_NAME, YOUTUBE_API_VERSION, developerKey=API_KEY)

pygame.mixer.init()

temp_save_path = resource_path("temp_audio")

if not os.path.exists(temp_save_path):
    #If it doesn't exist, create it
    os.makedirs((temp_save_path))


drivers = []
song_dict = {}

#with ThreadPoolExecutor() as executor:
#   future = executor.submit(init_audio_into_folder, temp_save_path)
#   driv = future.result() 
#   drivers.append(driv)




###

def init_audio_and_store(folderpath):
    driver = init_audio_into_folder(folderpath)
    drivers.append(driver)
    return driver

executor = ThreadPoolExecutor()
future = executor.submit(init_audio_and_store, temp_save_path)


def search_youtube(query):
    """Search YouTube for videos based on query."""
    response = youtube.search().list(
        q=query,
        part="snippet",
        type="video",
        maxResults=SEARCH_RESULTS_LIMIT,
    ).execute()
    return [
        {
            "title": item["snippet"]["title"],
            "url": f'https://www.youtube.com/watch?v={item["id"]["videoId"]}',
        }
        for item in response.get("items", [])
    ]

def download_thumbnail(video_url, save_location, filename):
    #omited
    pass


def rename_file_with_delay(dir_path, new_name):
    pass
    #def delayed_rename():
    #   try:
    #       time.sleep(10)  #Sleep for 10 seconds
#
    #       for file in os.listdir(dir_path):
    #           old_path = os.path.join(dir_path, file)
    #       new_path = os.path.join(dir_path, new_name)
#
    #       os.rename(old_path, new_path)
    #       print(f"File renamed to: {new_path}")
    #   except Exception as e:
    #       print(f"Error renaming file: {e}")
#
    #rename_thread = threading.Thread(target=delayed_rename)
    #rename_thread.start()




def add_to_playlist(pl_name, audio_title, song_dict, temp_save_path):
    try:
        #Open the JSON file in read mode
        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
            content = file.read().strip()  #Read and strip whitespace
            playlists = json.loads(content) if content else {}  #Parse or initialize empty
    except FileNotFoundError:
        #If the file does not exist, initialize an empty dictionary
        playlists = {}

    #Ensure the playlist exists in the JSON structure
    if pl_name not in playlists:
        playlists[pl_name] = []

    #Create the new tuple for the .mp3 and .png paths
    tup = [
        os.path.join(temp_save_path, f"{audio_title}.mp3"),
        os.path.join(resource_path("thumbnails"), f"{audio_title}.png")
    ]
    
    #Append the tuple if it's not already in the playlist
    if tup not in playlists[pl_name]:
        playlists[pl_name].append(tup)

    #Write the updated data back to the JSON file
    with open(resource_path('/some/path/FYS_APP/playlists.json'), 'w') as file:
        json.dump(playlists, file, indent=4)


def dwld_music(app_instance, url_todw, s_query, audio_title):
    if not os.path.exists(temp_save_path):
        os.makedirs((temp_save_path))

    thread = threading.Thread(target=get_audio_into_folder, args=(drivers[-1], url_todw))
    thread.start()

    #with ThreadPoolExecutor() as executor:
    #   future = executor.submit(init_audio_into_folder, (temp_save_path))
    #   driv = future.result() 
    #   drivers.append(driv)

    executor = ThreadPoolExecutor()
    future = executor.submit(init_audio_and_store, temp_save_path)

    app_instance.try_rename_audio(remove_lyrics(audio_title), (temp_save_path))




    #Perform YouTube search

    s_query = s_query.replace(" lyrics", " official music video")
    search_results = search_youtube(s_query)

    url_todw = remove_lyrics(search_results[0]['url'])

    download_thumbnail(url_todw, resource_path("thumbnails"), remove_lyrics(audio_title)+".png")

    #with open(resource_path('/some/path/FYS_APP/playlists.json'), 'w') as file:
    #   #playlists = json.load(file)
    #   #playlist = playlists[pl_name]

    for pl in song_dict:
        if song_dict[pl]:
            add_to_playlist(pl, os.path.join((temp_save_path), f"{remove_lyrics(audio_title)}.mp3"), song_dict, temp_save_path)


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("FYS")
        self.geometry(f"{1400}x{700}")
        self.attributes("-zoomed", True)
        #icon = tk.PhotoImage(file='icon.png') 
        #self.iconphoto(False, icon) 

        self.configure(fg_color="black")

        self.after_id = 0

        self.playlists = []

        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
            playlists = json.load(file)
            for plname in playlists:
                self.playlists.append(plname)

        self.pl_count = len(self.playlists)
        
        #Configure main grid
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure((2, 3), weight=0)
        self.grid_rowconfigure((0, 2, 3), weight=1)
        self.grid_rowconfigure(1, weight=2)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(4, minsize=90)

        #Main Frame
        self.main_frame = ctk.CTkFrame(self, bg_color="black", fg_color="black")
        self.main_frame.grid(row=0, column=1, rowspan=3, columnspan=3, sticky="nsew")
        self.main_frame.grid_rowconfigure(2, weight=0)  #Prevent the main content frame from stretching vertically


        self.shuffle = True
        self.loop = False


        self.current_playlist = "Default"



        #Control frame at the bottom of the main frame
        self.play_control_frame = tk.Frame(self, bg="#0f0f0d")
        self.play_control_frame.grid(row=4, column=0, columnspan=3, sticky="nsew")  #Placed at the bottom of the window

        self.play_control_frame.grid_rowconfigure(0, weight=0)
        self.play_control_frame.grid_columnconfigure((0, 1, 2, 3, 4), weight=0)
        self.play_control_frame.grid_columnconfigure(6, weight=2)
        self.play_control_frame.grid_columnconfigure(5, weight=1)
        #self.play_control_frame.grid_columnconfigure(0, maxsize=50)
 
        self.audio_file = None #resource_path("Adventure (no copy write ) free library of audio music.mp3")
        pygame.mixer.init()
        #pygame.mixer.music.load(self.audio_file)
        self.song_length = 60 #pygame.mixer.Sound(self.audio_file).get_length()
        
        #Playback state variables
        self.current_time = 0
        self.is_playing = False

        self.playing_emj = "⏸️" #"⏸"
        self.paused_emj = "▶️"
        self.bold_emj_font = "white"
        self.normal_emj_font = "grey"
        
        self.play_button = ctk.CTkButton(
            self.play_control_frame, text=self.paused_emj, font=("Arial", 25), fg_color="#0f0f0d", hover_color="black", width=35, command=self.toggle_play_pause
        )

        self.next_button = ctk.CTkButton(
            self.play_control_frame, text="⏭️", font=("Arial", 25), fg_color="#0f0f0d", hover_color="black", width=35, command=self.play_next
        )

        self.prev_button = ctk.CTkButton(
            self.play_control_frame, text="⏮️", font=("Arial", 25), fg_color="#0f0f0d", hover_color="black", width=35, command=self.play_previous
        )

        self.shuffle_button = ctk.CTkButton(
            self.play_control_frame, text="⤭", font=("Arial", 25), text_color=self.normal_emj_font, fg_color="#0f0f0d", hover_color="black", width=35, command=self.toggle_shuffle
        )

        self.loop_button = ctk.CTkButton(
            self.play_control_frame, text="⟲", font=("Arial", 25), text_color=self.normal_emj_font, fg_color="#0f0f0d", hover_color="black", width=35, command=self.toggle_loop
        )

        self.play_button.grid(row=0, column=2, padx=10, pady=(30, 0))
        self.next_button.grid(row=0, column=3, padx=10, pady=(30, 0))
        self.prev_button.grid(row=0, column=1, padx=10, pady=(30, 0))
        self.shuffle_button.grid(row=0, column=0, padx=(18, 5), pady=(30, 0))
        self.loop_button.grid(row=0, column=4, padx=(5, 28), pady=(30, 0))
        

        #Create slider
        self.slider = ctk.CTkSlider(
            self.play_control_frame, from_=0, to=100, 
            #width=800,
            command=self.slider_value_changed
        )
        self.slider.grid(row=0, column=5, padx=(18, 0), pady=(30, 0), sticky="ew")
        
        #Time label
        self.time_label = ctk.CTkLabel(
            self.play_control_frame, text="0:00 / 0:00", font=("Arial", 20)
        )
        self.time_label.grid(row=0, column=6, padx=(18, 18), pady=(30, 0))
        
        #Bind space key to play/pause
        self.bind('<space>', self.toggle_play_pause_space)
        
        #Progress tracking thread
        self.stop_thread = False
        self.progress_thread = threading.Thread(
            target=self.update_progress, daemon=True
        )
        self.progress_thread.start()

        self.image_label = None

        self.after_id = None


        #CONTROLS:
        thread1_med = threading.Thread(target=self.listen_for_media_keys)
        thread2_med = threading.Thread(target=self.listen_for_media_keys_1)

        thread1_med.start()
        thread2_med.start()



        #Sidebar Frame
        self.sidebar_frame = ctk.CTkFrame(self, width=300, corner_radius=0, fg_color="#0f0f0d")
        self.sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsew")

        self.sidebar_frame.grid_rowconfigure((2, 3, 4), weight=0)
        self.sidebar_frame.grid_rowconfigure(1, weight=2)
        self.sidebar_frame.grid_columnconfigure(0, weight=0)
        self.sidebar_frame.grid_rowconfigure(0, weight=2)
        self.sidebar_frame.grid_rowconfigure(0, minsize=50)
        self.sidebar_frame.grid_rowconfigure((5, 6), weight=0)

        #Playlist Name Entry
        self.plname_entry = ctk.CTkEntry(
            self.sidebar_frame, width=50, placeholder_text="New Playlist's Name..."
        )
        self.plname_entry.grid(row=0, column=0, padx=10, pady=(20, 10), sticky="new")


        #Scrollable Playlist Frame
        self.pl_scrollframe = ctk.CTkScrollableFrame(
            self.sidebar_frame, width=180, height=510, fg_color="#1d1d1d", bg_color="#1d1d1d", scrollbar_button_color="#1d1d1d", scrollbar_button_hover_color="black"
        )
        self.pl_scrollframe.grid(row=1, column=0, padx=10, pady=10, sticky="new")

        #self.rem_pl_button = ctk.CTkButton(self.sidebar_frame, width=100, height=25, fg_color="#0f0f0d", hover_color="black", text="Remove PL", command=self.rem_pl)
        self.edit_pl_button = ctk.CTkButton(self.sidebar_frame, width=100, height=25, fg_color="#0f0f0d", hover_color="black", text="Remove Selected Songs / Playlist", command=self.edit_pl)

        #self.rem_pl_button.grid(row=5, column=0, padx=10, pady=(10, 0), sticky="nsew")
        self.edit_pl_button.grid(row=6, column=0, padx=10, pady=(10, 0), sticky="nsew")

        #Tabview
        self.tabview = ctk.CTkTabview(self, width=250, fg_color="black")
        self.tabview.grid(row=0, column=1, rowspan=4, columnspan=3, padx=(20, 20), pady=(20, 20), sticky="nsew")

        #Add tabs
        self.tabview.add("PLAY")
        self.tabview.add("SEARCH")
        self.tabview.add("LYRICS")
        self.tabview.add("SETTINGS")

        #Configure tab columns
        self.tabview.tab("PLAY").grid_columnconfigure(0, weight=1)
        self.tabview.tab("SEARCH").grid_columnconfigure(0, weight=1)
        self.tabview.tab("SETTINGS").grid_columnconfigure(0, weight=1)

        self.tabview.configure()



        self.scrollable_frame1 = ctk.CTkFrame(self.tabview.tab("LYRICS"))
        self.scrollable_frame1.configure(fg_color="black")
        self.scrollable_frame1.pack(expand=True, fill="both", padx=10, pady=10)

        self.textbox11 = ctk.CTkTextbox(self.scrollable_frame1, wrap="word", fg_color="black", text_color="white", font=("Arial", 20, "normal"))
        self.textbox11.pack(expand=True, fill="both", side="left")

        #Scrollbar
        scrollbar01 = ctk.CTkScrollbar(self.scrollable_frame1, command=self.textbox11.yview)
        scrollbar01.pack(side="right", fill="both")
        self.textbox11.configure(yscrollcommand=scrollbar01.set)

    
        self.textbox11.configure(state="normal")
        self.textbox11.delete("1.0", "end")
        self.textbox11.insert("1.0", "")
        self.textbox11.configure(state="disabled")

        #def check_space_action(self):
        #   if self.tabview.get() == "PLAY":
        #       self.bind('<space>', self.toggle_play_pause)
        #   else:
        #       self.unbind('<space>')
#
#
        #   self.after(2000, self.check_space_action)


        #YouTube Search Section
        self.search_frame = ctk.CTkFrame(self.tabview.tab("SEARCH"))
        self.search_frame.pack(fill="x", padx=10, pady=10)

        #Search Entry
        self.search_entry = ctk.CTkEntry(
            self.search_frame, 
            placeholder_text="Search YouTube...", 
            width=600,
            bg_color="black"
        )






        self.results_container = tk.Frame(self.tabview.tab("SEARCH"), bg="#292929")
        self.results_container.pack(side="left", fill="both", expand=True, padx=(20, 0))

        #Canvas for scrolling
        self.results_canvas = tk.Canvas(self.results_container, bg="#292929")
        self.results_scrollbar = tk.Scrollbar(self.results_container, orient="vertical", command=self.results_canvas.yview, bg="#292929")
        self.scrollable_frame = tk.Frame(self.results_canvas, bg="#292929")

        #Configure scrolling
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.results_canvas.configure(
                scrollregion=self.results_canvas.bbox("all")
            )
        )

        #Checkboxes Frame (Right Side)
        self.checkboxes_frame = ctk.CTkFrame(self.tabview.tab("SEARCH"), width=200)
        self.checkboxes_frame.pack(side="right", fill="y", padx=10, pady=5, expand=True)

        self.checkbox_states = {}

        #Function to handle checkbox toggle
        def on_checkbox_toggle(name):
            print(f"{name} is {'checked' if self.checkbox_states[name].get() else 'unchecked'}")

            song_dict[name] = 1 if self.checkbox_states[name].get() else 0

            print(song_dict)

        for name in self.playlists:
            state = ctk.BooleanVar()  #Track state for each checkbox
            self.checkbox_states[name] = state  #Save state variable in the dictionary
            checkbox = ctk.CTkCheckBox(self.checkboxes_frame, text=name, font=("Arial", 20), variable=state, 
                                    command=lambda n=name: on_checkbox_toggle(n))
            checkbox.pack(anchor="w", pady=10, padx=10)
    



        #Create canvas window
        self.results_canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.results_canvas.configure(yscrollcommand=self.results_scrollbar.set)

        #Pack canvas and scrollbar
        self.results_canvas.pack(side="left", fill="both", expand=True)
        self.results_scrollbar.pack(side="right", fill="y")

        #Bind mousewheel event directly to the canvas
        self.results_canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.results_canvas.bind("<Button-4>", self._on_mousewheel)
        self.results_canvas.bind("<Button-5>", self._on_mousewheel)








        self.search_entry.pack(side="left", padx=10, pady=10, expand=True, fill="x")
        self.search_entry.bind("<Return>", self.perform_youtube_search)

        #Bind Enter key to createpl method
        self.plname_entry.bind("<Return>", lambda event: self.createpl())




        #self.songframecolor = "#1c1c1b"
#
        #self.songs_frame = tk.Frame(self.tabview.tab("PLAY"), bg=self.songframecolor)
        #self.songs_frame.pack(fill="both", expand=True)
#
        #self.canvas = tk.Canvas(self.songs_frame, bg=self.songframecolor)
        #self.scrollbar = tk.Scrollbar(self.songs_frame, orient="vertical", command=self.canvas.yview)
        #self.scrollable_frame = tk.Frame(self.canvas, bg=self.songframecolor)
        #self.scrollable_frame.pack(side="left", fill="both", expand=True)
#
        #self.songsbox = tk.Listbox(self.scrollable_frame, bg=self.songframecolor, font=("Arial", 14), selectmode=tk.SINGLE, height=10)
        #self.songsbox.pack(side="left", fill="both", expand=True)

        for pl in self.playlists:
            self.load_pl(pl)


















        self.is_playing = False
        self.music_files = self.load_music_files()
        self.col = 0
        self.initiated = False
        
        #Create and configure listbox
        self.song_listbox = tk.Listbox(
            self.tabview.tab("PLAY"), 
            selectmode=tk.SINGLE, 
            width=70, 
            height=15,
            font=("Arial", "20"),  #Modern font, regular weight
            background="#1E1E1E",            #Dark gray background
            foreground="#E0E0E0",            #Light gray text
            selectbackground="#0E0E1E",      #Slightly lighter gray for selection
            selectforeground="#FFFFFF",       #White text for selected item
            highlightbackground="#333333",    #Border color
            highlightthickness=1,            #Thinner border
            selectborderwidth=0,             #Remove 3D border effect
            borderwidth=0,                   #Remove default border
            activestyle='none'               #Remove default dotted line on active item
        )

        self.pl_label = ctk.CTkLabel(self.tabview.tab("PLAY"), text="")
        self.pl_label.pack(side="top", fill="x")

        self.song_listbox.pack(side="top", fill="both", expand=True, padx=10, pady=10)
        
        #self.scrollbar = ttk.Scrollbar(self.tabview.tab("PLAY"), orient=tk.VERTICAL, command=self.song_listbox.yview)
        #self.scrollbar.pack(side="right", padx=5, pady=5)
        #self.song_listbox.config(yscrollcommand=self.scrollbar.set)
  
        self.song_listbox.bind('<Double-Button-1>', lambda event: (self.play_music(), self.toggle_playing_emj()))
        self.song_listbox.bind("<Motion>", self.on_hover)
        self.song_listbox.bind("<Leave>", self.on_leave_listbox)  #For leaving the entire listbox

        self.drag_data = {"index": None, "item": None}
        self.song_listbox.bind("<ButtonPress-1>", self.on_drag_start)
        self.song_listbox.bind("<B1-Motion>", self.on_drag_motion)
        self.song_listbox.bind("<ButtonRelease-1>", self.on_drag_drop)



        self.bind_songs("Default")
        self.current_index = ra.randint(0, self.song_listbox.size()-1) if self.song_listbox.size()-1 > 0 else 0




    def listen_for_media_keys(self):
        device = InputDevice(DEVICE_PATH0)
        
        print(f"Listening for media keys on {device.path}...")
        
        #Loop to listen to events
        try:
            for event in device.read_loop():
                if event.type == ecodes.EV_KEY:
                    key_event = categorize(event)
                    
                    #Check if the event corresponds to a key press
                    if key_event.keystate == key_event.key_down:
                        if key_event.keycode == "KEY_PLAYPAUSE":
                            self.toggle_play_pause(event=None)
                        elif key_event.keycode == "KEY_NEXTSONG":
                            self.play_next()
                        elif key_event.keycode == "KEY_PREVIOUSSONG":
                            self.play_previous()
                        #elif key_event.keycode == "KEY_VOLUMEUP":
                        #   print("Volume Up")
                        #elif key_event.keycode == "KEY_VOLUMEDOWN":
                        #   print("Volume Down")
                        
                        #Detect function keys F10, F11, F12
                        elif key_event.keycode == "KEY_F10":
                            self.play_previous()
                        elif key_event.keycode == "KEY_F11":
                            self.toggle_play_pause(event=None)
                        elif key_event.keycode == "KEY_F12":
                            self.play_next()
                        
                        #Add more key mappings as needed
                        else:
                            print(f"Other Key: {key_event.keycode}")
        except:
            pass

    def listen_for_media_keys_1(self):
        print("did1")
        device = InputDevice(DEVICE_PATH1)
        
        print(f"Listening for media keys on {device.path}...")
        while True:
            #Loop to listen to events
            for event in device.read_loop():
                print("did2")
                if event.type == ecodes.EV_KEY:
                    print("did3")
                    key_event = categorize(event)
                    
                    #Check if the event corresponds to media key presses
                    if key_event.keystate == key_event.key_down:
                        print("did4")
                        if key_event.keycode == "KEY_PAUSECD" or key_event.keycode == "KEY_PLAYCD":
                            self.toggle_play_pause(event=None)
                            print("did")
                        elif key_event.keycode == "KEY_NEXTSONG":
                            self.play_next()
                        elif key_event.keycode == "KEY_PREVIOUSSONG":
                            self.play_previous()
                        #elif key_event.keycode == "KEY_VOLUMEUP":
                        #   print("Volume Up")
                        #elif key_event.keycode == "KEY_VOLUMEDOWN":
                        #   print("Volume Down")
                        #Add more media keys as needed
                        #else:
                        #   print(f"Other Key: {key_event.keycode}")








    def rem_pl(self):
        pass


    def edit_pl(self):

        selected_indices = list(map(int, self.song_listbox.curselection()))

        #Open and load the JSON data
        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
            playlists = json.load(file)

        #Check if the current playlist exists in the data
        if self.current_playlist in playlists:
            playlist = playlists[self.current_playlist]

            #Delete selected items from the Listbox in reverse order
            for index in reversed(selected_indices):
                self.song_listbox.delete(index)

            #Remove corresponding entries from the playlist
            playlist = [entry for i, entry in enumerate(playlist) if i not in selected_indices]

            #Update the playlist in the dictionary
            if playlist:
                playlists[self.current_playlist] = playlist
            else:
                #Delete the entire playlist if it's empty
                del playlists[self.current_playlist]

        #Write the updated playlists back to the JSON file
        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'w') as file:
            json.dump(playlists, file, indent=4)



        #selected_indices = self.song_listbox.curselection()
#
        #with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
        #   playlists = json.load(file)
        #   playlist = playlists[self.current_playlist]
#
        #   self.song_listbox.delete(selected_indices)
        #   playlist = [entry for i, entry in enumerate(playlist) if i != selected_indices]
#
        #   if self.song_listbox.size() == 0:
        #       del playlist
#
#
        ##update it (apply changes)
        #with open("/some/path/FYS_APP/playlists.json", "w") as file:
        #   json.dump(playlists, file, indent=4)




        
    


    def re_order(self):
        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
            playlists = json.load(file)

        if self.current_playlist in playlists:
            playlist = playlists[self.current_playlist]

            #Retrieve current Listbox items
            listbox_items = self.song_listbox.get(0, END)

            #Map Listbox items back to playlist entries
            reordered_playlist = []
            for song_name in listbox_items:
                matched_entry = find_most_similar_entry(song_name, playlist)
                if matched_entry:
                    reordered_playlist.append(matched_entry)
                else:
                    print(f"Warning: Could not find a match for '{song_name}' in the playlist.")

            #Update the JSON playlist with the new order
            playlists[self.current_playlist] = reordered_playlist

            #Write changes back to the JSON file
            with open(resource_path('/some/path/FYS_APP/playlists.json'), 'w') as file:
                json.dump(playlists, file, indent=4)

            print("Playlist reordered and JSON file updated.")
        else:
            print(f"Playlist '{self.current_playlist}' not found in JSON data.")
            
        

    def toggle_shuffle(self):
        self.shuffle = not self.shuffle
        font = self.bold_emj_font if self.shuffle else self.normal_emj_font
        self.shuffle_button.configure(text_color=font)

    def toggle_loop(self):
        self.loop = not self.loop
        font = self.bold_emj_font if self.loop else self.normal_emj_font
        self.loop_button.configure(text_color=font)

    def toggle_play_pause_space(self, event):
        focused_widget = self.focus_get()  #Get the currently focused widget
        #if not isinstance(focused_widget, ctk.CTkEntry):
        if self.tabview.get() == "PLAY" or self.tabview.get() == "LYRICS" or self.tabview.get() == "SETTINGS":
            new_emj = self.paused_emj if self.is_playing else self.playing_emj
            self.play_button.configure(text=new_emj)
            if not self.is_playing:
                #If not currently playing
                if pygame.mixer.music.get_busy():
                    #If music was paused, unpause
                    pygame.mixer.music.unpause()
                else:
                    #If no music is playing, start from beginning or last position
                    try:
                        pygame.mixer.music.play(start=self.current_time)
                    except:
                        pass
                self.is_playing = True
            else:
                #Pause music and store current position
                pygame.mixer.music.pause()
                #Get current position (in milliseconds)
                current_pos = pygame.mixer.music.get_pos()
                #Update current time only if a valid position is returned
                if current_pos != -1:
                    self.current_time += current_pos / 1000
                self.is_playing = False


    def toggle_play_pause(self, event=None):
        new_emj = self.paused_emj if self.is_playing else self.playing_emj
        self.play_button.configure(text=new_emj)
        if not self.is_playing:
            #If not currently playing
            if pygame.mixer.music.get_busy():
                #If music was paused, unpause
                pygame.mixer.music.unpause()
            else:
                #If no music is playing, start from beginning or last position
                try:
                    pygame.mixer.music.play(start=self.current_time)
                except:
                    pass
            self.is_playing = True
        else:
            #Pause music and store current position
            pygame.mixer.music.pause()
            #Get current position (in milliseconds)
            current_pos = pygame.mixer.music.get_pos()
            #Update current time only if a valid position is returned
            if current_pos != -1:
                self.current_time += current_pos / 1000
            self.is_playing = False


    def slider_value_changed(self, value):
        """Update song position when slider is moved."""
        #Convert slider percentage to actual time
        seek_time = (value / 100) * self.song_length
        
        #Stop and restart music at new position
        pygame.mixer.music.rewind()
        pygame.mixer.music.play(start=seek_time)
        self.current_time = seek_time
        self.is_playing = True


    def format_time(self, seconds):
        """Convert seconds to MM:SS format."""
        minutes = int(seconds // 60)
        secs = int(seconds % 60)
        return f"{minutes}:{secs:02d}"
    
    def update_progress(self):
        """Continuously update slider and time label."""
        while not self.stop_thread:
            if self.is_playing and pygame.mixer.music.get_busy():
                #Get current position
                current_pos = pygame.mixer.music.get_pos() / 1000 + self.current_time
                
                
                #Update slider position
                if self.song_length > 0:
                    slider_pos = (current_pos / self.song_length) * 100
                    self.slider.set(slider_pos)
                    #print("########works")

                if self.song_length - current_pos < 0.6:
                    self.play_next()
                
                print(current_pos, self.current_time, self.song_length, slider_pos)


                #Update time label
                current_formatted = self.format_time(current_pos)
                total_formatted = self.format_time(self.song_length)

                name = os.path.splitext(os.path.basename(self.audio_file))[0].removesuffix(".mp3")

                self.time_label.configure(
                    text=f"{current_formatted} / {total_formatted}   |   {remove_lyrics(name)}"
                )

                try:
                    items = self.song_listbox.get(0, tk.END)
                    self.current_index = items.index(name)
                except:
                    pass

            #Small delay to reduce CPU usage
            time.sleep(0.1)



    





    def on_drag_start(self, event):
            #Get the index of the item under the cursor
            self.drag_data["index"] = self.song_listbox.nearest(event.y)
            if self.drag_data["index"] is not None:
                #Store the item's text
                for _ in range(2):
                    self.drag_data["item"] = re.sub(r'^\d+\.\s*', '', self.song_listbox.get(self.drag_data["index"]))
                print(self.drag_data["item"])

    def on_drag_motion(self, event):
        #Determine the current index under the cursor
        index = self.song_listbox.nearest(event.y)
        if index != self.drag_data["index"] and self.drag_data["item"] is not None:
            #Remove the item from its current position
            self.song_listbox.delete(self.drag_data["index"])
            #Insert the item at the new position
            for _ in range(2):
                new_item = re.sub(r'^\s*\d+\.\s*', '', self.drag_data["item"])
            print(new_item)
            self.song_listbox.insert(index, new_item)
            #Update the drag index
            self.drag_data["index"] = index

    def on_drag_drop(self, event):
        if self.drag_data["item"] is not None:
            #Finalize the item position
            drop_index = self.song_listbox.nearest(event.y)
            self.song_listbox.delete(self.drag_data["index"])
            for _ in range(2):
                new_item = re.sub(r'^\s*\d+\.\s*', '', self.drag_data["item"])
            self.song_listbox.insert(drop_index, new_item)
            print(new_item)
            self.update_music_files()
            self.reindex_listbox()
            self.drag_data = {"index": None, "item": None}

        self.re_order()

    def reindex_listbox(self):
        for i in range(self.song_listbox.size()):
            current_text = self.song_listbox.get(i)
            #Remove old numbering and add updated numbering
            new_text = re.sub(r'^\s*\d+\.\s*', '', current_text)
            self.song_listbox.delete(i)
            spacer = " " if i < 9 else ""
            self.song_listbox.insert(i, f"{spacer}{i + 1}. {new_text}")
            
        self.music_files = [
            re.sub(r'^\d+\.\s*', '', self.song_listbox.get(i))
            for i in range(self.song_listbox.size())
        ]
        
        self.highlight_playing_item(self.current_index)
        self.select_item(self.current_index)

    def update_music_files(self):
        #Sync the `music_files` list with the current Listbox order
        self.music_files = [
            re.sub(r'^\d+\.\s*', '', self.song_listbox.get(i))
            for i in range(self.song_listbox.size())
        ]

    def on_hover(self, event):
        #Get the item under the cursor
        if self.initiated == False:
            #self.update_song_list()
            self.update_idletasks()
            self.initiated = True
    
        index = self.song_listbox.nearest(event.y)
        for i in range(self.song_listbox.size()):
            if i != self.current_index:  #Keep playing item's color unchanged
                self.song_listbox.itemconfig(i, bg='#1E1E1E')
        if index != self.current_index:
            self.song_listbox.itemconfig(index, bg='#0E0E0E')
            #print("adjusted index")
            self.current_index = index


    def on_leave_listbox(self, event):
        for i in range(self.song_listbox.size()):
            if i != self.current_index:  #Don't change playing item's color
                self.song_listbox.itemconfig(i, bg='#1E1E1E')
        
        #self.create_controls()
        #self.update_song_list()
        self.update_idletasks()
    
    def load_music_files(self):
        music_path = Path(resource_path("/temp_audio"))
        supported_formats = ('.mp3', '.wav', '.ogg')
        return [f.name for f in music_path.glob("*") if f.suffix.lower() in supported_formats]
    
    #def create_controls(self):
    #   control_frame = ttk.Frame(self)
    #   control_frame.grid(row=self.col + 1, column=0, columnspan=2, pady=10)
    #   
    #   self.prev_button = ttk.Button(control_frame, text="Previous", command=self.play_previous)
    #   self.prev_button.grid(row=0, column=0, padx=5)
    #   
    #   self.play_button = ttk.Button(control_frame, text="Play", command=self.toggle_play)
    #   self.play_button.grid(row=0, column=1, padx=5)
    #   
    #   self.next_button = ttk.Button(control_frame, text="Next", command=self.play_next)
    #   self.next_button.grid(row=0, column=2, padx=5)
    #   
    #   self.volume_scale = ttk.Scale(control_frame, from_=0, to=100, orient=tk.HORIZONTAL,
    #                               command=self.set_volume)
    #   self.volume_scale.set(70)  #Default volume
    #   self.volume_scale.grid(row=0, column=3, padx=20)
    
    def highlight_playing_item(self, index):
        #Reset background color of all items
        for i in range(self.song_listbox.size()):
            self.song_listbox.itemconfig(i, bg='#1E1E1E')  #Dark gray background
        
        #Highlight the currently playing item
        self.song_listbox.itemconfig(index, bg='#404040')
    
    def select_item(self, index):
        self.song_listbox.selection_clear(0, tk.END)
        self.song_listbox.selection_set(index)
        self.song_listbox.activate(index)
        self.song_listbox.see(index)
    
    def remove_after_keyword(self, text, keyword):
        index = text.lower().find(keyword.lower())
        if index != -1:
            return text[:index].strip()
        return text
    

    def play_song(self, song_name):
        self.current_song = song_name
        self.update_playback_status(song_name)
        print(f"Playing: {song_name}")


    def renumber_listbox_items(self):
        for i in range(self.song_listbox.size()):
            item_text = re.sub(r'^\d+\.\s*', '', self.song_listbox.get(i))
            self.song_listbox.delete(i)
            spacer = " " if i < 9 else ""
            self.song_listbox.insert(i, f"{spacer}{i + 1}. {item_text}")

    
    def update_song_list(self):
        self.song_listbox.delete(0, tk.END)
        for i, song_file in enumerate(self.music_files):
            song_file = re.sub(r'^\d+\.\s*', '', song_file)
            song_file = self.remove_after_keyword(song_file, "by")


            current_text = self.song_listbox.get(i)
            #Remove old numbering and add updated numbering
            new_text = re.sub(r'^\d+\.\s*', '', current_text)
            self.song_listbox.delete(i)



            spacer = " " if i < 9 else ""
            self.song_listbox.insert(tk.END, f"{spacer}{i + 1}. {song_file.removesuffix(".mp3")}")

    def toggle_playing_emj(self):
        self.is_playing = True
        new_emj = self.playing_emj if self.is_playing else self.paused_emj
        print("does stuff")
        self.play_button.configure(text=new_emj)
    
    def play_music(self, event=None):

        #self.update_progress()

        if 0 <= self.current_index < self.song_listbox.size():
            current_pl_songs = self.song_listbox.get(0, tk.END)
            pth = os.path.join(resource_path("temp_audio"), current_pl_songs[self.current_index]+".mp3")
            pth2 = os.path.join(resource_path("temp_audio"), find_most_similar_file(pth, resource_path("temp_audio/")))
            print(pth2)
            pygame.mixer.music.load(pth2)

            #try:
            #   print("tried")
            #   print(f"path1: {os.path.join("/some/path/FYS/temp_audio", find_most_similar_file(pth))}")
            #   pygame.mixer.music.load(os.path.join("/home/some/path/Downloads/FYS/temp_audio", pth))
            #except:
            #   print("exception")
            #   pth_sim = os.path.join("/home/some/path/Downloads/FYS/temp_audio", find_most_similar_file(pth))
            #   print(f"path sim: {pth_sim}")
            #   pygame.mixer.music.load(pth_sim)


            print(self.current_index)
            print(f"from {self.song_listbox.size()}")

            self.audio_file = pth2 #os.path.join("/home/some/path/Downloads/FYS/temp_audio", self.music_files[self.current_index]+".mp3")
            self.song_length = pygame.mixer.Sound(self.audio_file).get_length()

            pygame.mixer.music.play()
            self.slider.set(0)
            self.current_time = 0
            self.is_playing = True
            self.highlight_playing_item(self.current_index)
            self.select_item(self.current_index)
            #self.play_button.config(text="Pause")



            #grid the cover:
            pth = os.path.join(resource_path("temp_audio"), current_pl_songs[self.current_index]+".png")
            pth3 = os.path.join(resource_path("thumbnails"), find_most_similar_file(pth, resource_path("thumbnails/")))

            image = Image.open(pth3)

            width = 300
            ratio = width/image.width
            height = int(image.height * ratio)
            #height = 100
            #ratio = height/image.height
            #width = int(image.width * ratio)
            resized = image.resize((width, height))

            photo = ImageTk.PhotoImage(resized)

            try:
                self.image_label.destroy()
                print("worked")
            except:
                pass

            self.image_label = tk.Label(self.sidebar_frame, image=photo)
            self.image_label.image = photo  #Keep a reference!
            self.image_label.grid(row=7, column=0, pady=(20, 0))

            #update lyrics:
            #Initial lyrics
            #lyrics00 = get_lyrics(remove_lyrics(current_pl_songs[self.current_index]))
            #self.textbox11.configure(state="normal")
            #self.textbox11.delete("1.0", "end")
            #self.textbox11.insert("1.0", lyrics00)
        self.textbox11.configure(state="disabled")


        randname = remove_lyrics(current_pl_songs[self.current_index])[3:]
        print("got here")
        
        print(f"THE NAME SCRAPED1: {remove_lyrics(current_pl_songs[self.current_index])}")
        
        
        filename = f"lyrics/{randname}.txt"
        if os.path.exists(filename):
            print("got here")
            with open(filename, "r", encoding="utf-8") as file:
                lyr =  file.read()
                print("found file!")
            
                self.textbox11.configure(state="normal")
                self.textbox11.delete("1.0", "end")
                self.textbox11.insert("1.0", lyr)
                self.textbox11.configure(state="disabled")

                #self.stop_checking_lyrics()
        else:
            print("got here")
            thread = threading.Thread(target=get_lyrics, args=(randname,)) #remove_lyrics(current_pl_songs[self.current_index]),))
            thread.start()
            print("starting")
            
            print("failed")

            #executor = ThreadPoolExecutor()
            #future = executor.submit(init_audio_and_store, temp_save_path)

        #self.start_checking_lyrics()

        
    def check_lyrics(self):
        print("checked")
        current_pl_songs = self.song_listbox.get(0, tk.END)
        
        self.textbox11.configure(state="disabled")

        randname = remove_lyrics(current_pl_songs[self.current_index])[3:]
        #thread = threading.Thread(target=get_lyrics, args=(randname,)) #remove_lyrics(current_pl_songs[self.current_index]),))
        #thread.start()
        print(f"THE NAME SCRAPED: {remove_lyrics(current_pl_songs[self.current_index])}")
        
        filename = f"lyrics/{randname}.txt"
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as file:
                lyr =  file.read()
                print("found file!")
            
                self.textbox11.configure(state="normal")
                self.textbox11.delete("1.0", "end")
                self.textbox11.insert("1.0", lyr)
                self.textbox11.configure(state="disabled")

                #self.stop_checking_lyrics()
        else:
            print("failed")

    def start_checking_lyrics(self):
        self.check_lyrics()
        self.after_id0 = self.after(3000, self.start_checking_lyrics)  #Store the ID for cancellation

    def stop_checking_lyrics(self):
        if self.after_id0:
            self.after_cancel(self.after_id0)  #Stop the repeated checking
            self.after_id0 = None  #Reset the ID

    def toggle_play(self):
        if self.is_playing:
            pygame.mixer.music.pause()
            self.play_button.config(text="Play")
            self.is_playing = False
        else:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.unpause()
            else:
                self.play_music()
            #self.play_button.config(text="Pause")
            self.is_playing = True

    def play_next(self):
        print(f"CURRENT INDEX{self.current_index}")
        a = ra.randint(0, self.song_listbox.size()) if self.shuffle else 1

        if not self.loop:
            self.current_index = (self.current_index + a) % self.song_listbox.size()

        self.play_music()
    
    def play_previous(self):
        current_pos = pygame.mixer.music.get_pos() / 1000 + self.current_time
        prog = current_pos / self.song_length

        a = 0 if prog > 0.2 else 1
        self.current_index = (self.current_index - a) % self.song_listbox.size()
        self.play_music()
    
    def set_volume(self, value):
        volume = float(value) / 100
        pygame.mixer.music.set_volume(volume)















    def add_diff_pl(self):
        pass
        #check the checkbox_states dict and add the path tuples of the song from the current playlist, to other playlists, based on the updated dict, in which the new playlists are checked



    def on_checkbox_toggle(self, name):
        print(f"{name} is {'checked' if self.checkbox_states[name].get() else 'unchecked'}")

        song_dict[name] = 1 if self.checkbox_states[name].get() else 0

        print(song_dict)

        #Create a checkbox for each name
    def set_pl_menu(self):
        name = self.playlists[-1]
        state = ctk.BooleanVar()  #Track state for each checkbox
        self.checkbox_states[name] = state  #Save state variable in the dictionary
        checkbox = ctk.CTkCheckBox(self.checkboxes_frame, text=name, font=("Arial", 20), variable=state, 
                                command=lambda n=name: self.on_checkbox_toggle(n))
        checkbox.pack(anchor="w", pady=10, padx=10)


    def _on_mousewheel(self, event):
        """Enable smooth scrolling with mouse wheel or trackpad."""
        if self.results_canvas.winfo_exists():  #Check if the canvas still exists
            if event.num == 5 or event.delta < 0:
                self.results_canvas.yview_scroll(1, "units")
            elif event.num == 4 or event.delta > 0:
                self.results_canvas.yview_scroll(-1, "units")





     #if os.path.exists(final_path):
            #   print("exists_final")
            #   try:
            #       pygame.mixer.init()
            #       pygame.mixer.music.load(final_path)
            #       pygame.mixer.music.play()
            #       if self.after_id != None:
            #           self.after_cancel(self.after_id)
            #           return
            #       return
            #   except Exception as e:
            #       print("failed playing the file")
            #       print(e)

    def try_rename_audio(self, audio_title, temp_save_path):
        def move_audio():
            final_path = os.path.join((temp_save_path), f"{audio_title}.mp3")

            if os.path.isdir((temp_save_path)):
                #for file in os.listdir(temp_save_path):
                rename_file_with_delay((temp_save_path), audio_title+".mp3")

                #try:
                #   if os.path.exists((final_path)):
                #       pygame.mixer.init()
                #       pygame.mixer.music.load((final_path))
                #       pygame.mixer.music.play()
                #       if self.after_id != None:
                #           self.after_cancel(self.after_id)
                #           return
                #   else:
                #       similar_path = (find_most_similar_file(final_path))
                #       if similar_path:
                #           pygame.mixer.init()
                #           pygame.mixer.music.load((f"temp_audio/{similar_path}"))
                #           pygame.mixer.music.play()
                #           if self.after_id != None:
                #               self.after_cancel(self.after_id)
                #               return

                if self.after_id != None:
                    self.after_cancel(self.after_id)
                    return

                #except Exception as e:
                #   print(e)

                print("still downloading, retrying to play audio...")

            self.after_id = self.after(200, move_audio)
        self.after_id = self.after(200, move_audio)


    def perform_youtube_search(self, event=None):
        """Perform YouTube search and display results."""
        #Clear previous results
        for widget in self.results_container.winfo_children():
            widget.destroy()

        search_query = self.search_entry.get().strip() +" lyrics"
        if not search_query:
            return

        #Perform YouTube search
        search_results = search_youtube(search_query)

        #Display results
        for i, result in enumerate(search_results):
            #Result Frame
            result_frame = ctk.CTkFrame(self.results_container)
            result_frame.pack(fill="x", padx=5, pady=5)

            #Title Label
            result_title = remove_lyrics(result['title'])
            title_label = ctk.CTkLabel(
                result_frame, 
                text=result_title,
                font=("Arial", 20),
                wraplength=600
            )
            title_label.pack(side="left", padx=10, pady=5, expand=True, fill="x")

            #Download Button
            download_button = ctk.CTkButton(
                result_frame,
                width=36,
                text="+",
                font=("Arial", 25),
                command=lambda s=search_query, o=result["url"], q=result['title']:
                    dwld_music(self, url_todw=o, s_query=s, audio_title=q)
        )

            download_button.pack(side="right", padx=10, pady=5)



    #create tk frame for songs to bind to

    #for widget in self.results_container.winfo_children():
    #   widget.destroy()





#ADD REMOVAL BUTTONS! ########################################################################################################################################################################################################
#ADD ADD TO OTHER PL BUTTON
#HIGHLIGHT WHEN PLAYING AND MANY OTHER UX THINGS TO FIX!

    def bind_songs(self, pl_name):
        self.current_playlist = pl_name
        self.pl_label.configure(text=pl_name)


        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
            playlists = json.load(file)
            playlist = playlists[pl_name]

            self.song_listbox.delete(0, 'end')

            for i, mp3_png in enumerate(playlist):
                songname = os.path.splitext(os.path.basename(mp3_png[0]))[0]
                songname = find_most_similar_file(songname, resource_path("temp_audio/"))
                spacer = " " if i < 9 else ""
                try:
                    self.song_listbox.insert(tk.END, f"{spacer}{i + 1}. {remove_lyrics(songname.removesuffix(".mp3"))}")
                except:
                    pass
                #self.song_listbox.itemconfig(i%len(playlist), {'bg': 'black'})

                print(os.path.splitext(os.path.basename(mp3_png[0]))[0])
                
    


    def reorder_json(self, neworder):
        pass




    def add_playlist(self, pl_name):
        #Check if the JSON file exists
        if os.path.exists(resource_path('/some/path/FYS_APP/playlists.json')):
            #If it exists, open and load the file
            with open(resource_path('/some/path/FYS_APP/playlists.json'), 'r') as file:
                playlists = json.load(file)
        else:
            #If the file doesn't exist, create an empty playlist dictionary
            playlists = {}

        #Check if the playlist already exists, if not, create a new empty playlist
        if pl_name not in playlists:
            playlists[pl_name] = []

        #Write the updated playlists back to the JSON file
        with open(resource_path('/some/path/FYS_APP/playlists.json'), 'w') as file:
            json.dump(playlists, file, indent=4)





    def createpl(self):
        #Get playlist name and validate
        plname = self.plname_entry.get().strip()
        if not plname:
            return


        #Create playlist button
        pl_button = ctk.CTkButton(
            self.pl_scrollframe, 
            text=plname, 
            height=40,
            font=("Arial", 20),
            fg_color="#1d1d1d", hover_color="black",
            border_spacing=10,
            corner_radius=None,
            command=lambda name=plname: ( 
                self.tabview.set("PLAY"),
                self.bind_songs(pl_name=name),
            )
        )
        pl_button.pack(pady=0, fill="x")

        self.add_playlist(plname)
        self.playlists.append(plname)
        self.set_pl_menu()
        self.plname_entry.delete(0, 'end')
        self.pl_count += 1


    def load_pl(self, plname):
        pl_button = ctk.CTkButton(
            self.pl_scrollframe, 
            text=plname, 
            height=40,
            font=("Arial", 20),
            fg_color="#1d1d1d", hover_color="black",
            corner_radius=None,
            command=lambda name=plname: ( 
                self.tabview.set("PLAY"),
                self.bind_songs(pl_name=name)
            )
        )
        pl_button.pack(pady=0, fill="x")

if __name__ == "__main__":
    app = App()
    app.mainloop()
