import speech_recognition as sr
import win32com.client as wc
import webbrowser
import tkinter as tk
import pygame
import os
import datetime



speaker = wc.Dispatch("SAPI.Spvoice")

#todo:take command here to recognize and listen human voice
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold=1
        audio=r.listen(source)
        try:
            query=r.recognize_google(audio,language="en-in")
            print(f"user said: {query}")
            return query
        except Exception as e:
            return "some error occur, my fault"



speaker.speak("hello... i am autobot")
while 1:

    print("Listening...")
    s = input()
    speaker.speak(s)
    task = takeCommand()
    speaker.speak(task)

    #todo:adding multiple sites
    sites = [["youtube", "https://youtube.com"], ["wikipedia", "https://wikipedia.com"], ["google", "https://google.com"]]
    for site in sites:
        if f"open {site[0]}".lower() in task.lower():
            speaker.speak(f"opening {site[0]} sir... ")
            webbrowser.open(site[1])
    #todo: adding multiple songs from pc
    # musics =[["bom diggy diggy", "D:\music\Bom-Diggy-Diggy_(webmusic.cc).mp3"], ["dil chori karke", "D:\music\Dil Chori - Sonu Ke Titu Ki Sweety -190Kbps [DJMaza.Info].mp3"],["kala chashma", "D:\music\Kala Chashma BBD - DJ Shadow Dubai Remix 190Kbps.mp3"]]
    # for music in musics:
    #     if f"play {music[0]}".lower() in task.lower():
    #         speaker.speak(f"playing {music[0]}")
    #         music_file = f"{music[1]}"
    #
    #         # Play the music file.
    #         pygame.mixer.init()
    #         pygame.mixer.music.load(music_file)
    #         pygame.mixer.music.play()
    #         # if "stop it":
    #         #     pygame.mixer.music.pause()
    #todo:time function
    if "time bolo" in task:
        hr = datetime.datetime.now().strftime("%H")
        min = datetime.datetime.now().strftime("%M")
        speaker.speak(f" time hai {hr} bajke {min} minute")

    if"open aura wallpaper".lower() in task.lower()  :
        os.system("C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Aura Wallpaper Creator.lnk")



