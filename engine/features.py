from playsound import playsound
import eel

# playing assistent sound option

def playAssistentSound():
    music_dir = "www\\assets\\audio\\start_sound.wav"
    playsound(music_dir)
    
@eel.expose
def playAssistentSound1():
    music_dir = "www\\assets\\audio\\mic_sound.mp3"
    playsound(music_dir)