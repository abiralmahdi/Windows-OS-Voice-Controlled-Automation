import speech_recognition as sr
import os
from gtts import gTTS
import sounddevice as sd
import soundfile as sf

"""
open something
create file "name" powerpoint
"""


def text_to_speech(text):
    tts = gTTS(text=text, lang='en')
    tts.save(os.getcwd()+"/temp.mp3")  # Save the generated speech to a temporary file
    data, samplerate = sf.read(os.getcwd()+"/temp.mp3")
    sd.play(data, samplerate)
    sd.wait()
    os.remove(os.getcwd()+"/temp.mp3")


def listen_microphone():
    # Initialize recognizer
    recognizer = sr.Recognizer()
    # Use microphone as source
    with sr.Microphone() as source:
        print("Say something...")
        recognizer.adjust_for_ambient_noise(source)  # Adjust for ambient noise
        # Listen for user input
        audio = recognizer.listen(source)
    try:
        print("Processing audio...")
        # Recognize speech using Google Speech Recognition
        text = recognizer.recognize_google(audio)
        return text

    except sr.UnknownValueError:
        print("Speech Recognition could not understand audio")

    except sr.RequestError as e:
        print("Could not request results from Google Speech Recognition service; {0}".format(e))

def makeDirectory(name):
    # Create a directory
    path = os.getcwd()
    os.mkdir(path+"/"+name)
    print("Directory '%s' created" % name)


def changeDirectory(name):
    # Change the current working directory
    path = os.getcwd()
    path = path+"/"+name
    os.chdir(path)
    os.startfile(path)

def createFile(name, type):
    # Create a file
    path = os.getcwd()
    if type == "text" or type=="notepad" or type=="txt" or type=="Text" or type=="Notepad" or type=="TXT":        
        file = open(path+"/"+name+".txt", "w")
    elif type == "word" or type=="Word" or type=="Doc" or type=="doc":
        file = open(path+"/"+name+".doc", "w")
    elif type == "pdf" or type=="PDF" or type=="Pdf" or type=="Pdf":
        file = open(path+"/"+name+".pdf", "w")
    elif type == "powerpoint" or type=="Powerpoint" or type=="ppt" or type=="PPT" or type=="Ppt" or type=="Ppt" or type=="PPT" or type=="PowerPoint" or type=="Powerpoint":
        file = open(path+"/"+name+".ppt", "w")
    elif type == "excel" or type=="Excel" or type=="xls" or type=="XLS" or type=="Xls" or type=="Xls" or type=="XLS":
        file = open(path+"/"+name+".xls", "w")
    else:
        file = open(path+"/"+name+".txt", "w")  # Default to .txt
    file.close()    


def shutdown():
    # Shutdown the computer
    os.system("shutdown /s /t 1")

def restart():
    # Restart the computer
    os.system("shutdown /r /t 1")

def openCommandPrompt():
    # Open the command prompt
    os.system("start cmd")

def openNotepad():
    # Open notepad
    os.system("start notepad")

def openCalculator():
    # Open calculator
    os.system("start calc")

def openPaint():
    # Open paint
    os.system("start mspaint")

def openFileExplorer():
    # Open file explorer
    os.system("start explorer")

def openBrowser():
    # Open browser
    try:
        os.system("start chrome")
    except:
        os.system("start firefox")

def main():
    text = "Please say something"
    print(text)
    text_to_speech(text)    

    inputUser = listen_microphone()
    print("You said: ", inputUser)
    if inputUser == None:
        main()
    elif inputUser == "exit":
        exit()
    inputs = inputUser.split()
    if "restart" in inputs or "Restart" in inputs or "reboot" in inputs or "Reboot" in inputs:
        text_to_speech("Restarting your PC")
        restart()
    elif "command prompt" in inputs or "cmd" in inputs or "Command Prompt" in inputs or "CMD" in inputs:
        text_to_speech("Opening Command Prompt")
        openCommandPrompt()
    elif "notepad" in inputs or "Notepad" in inputs or "text editor" in inputs or "Text Editor" in inputs:
        text_to_speech("Opening notepad")
        openNotepad()
    elif "calculator" in inputs or "Calculator" in inputs or "math" in inputs or "Math" in inputs:
        text_to_speech("Opening calculator")
        openCalculator()
    elif "paint" in inputs or "Paint" in inputs or "drawing" in inputs or "Drawing" in inputs:
        text_to_speech("Opening paint")
        openPaint()
    elif "shutdown" in inputs or "Shutdown" in inputs or "power off" in inputs or "Power Off" in inputs:
        text_to_speech("Shutting down")
        shutdown()
    elif "file explorer" in inputs or "File Explorer" in inputs or "explorer" in inputs or "Explorer" in inputs:
        text_to_speech("Opening file explorer")
        openFileExplorer()
    elif "browser" in inputs or "Browser" in inputs or "internet" in inputs or "Internet" in inputs or "web" in inputs or "Web" in inputs or "chrome" in inputs or "Chrome" in inputs or "firefox" in inputs or "Firefox" in inputs or "google" in inputs or "Google" in inputs or "search" in inputs or "Search" in inputs or "surf" in inputs or "Surf" in inputs or "browse" in inputs or "Browse" in inputs or "webpage" in inputs or "Webpage" in inputs:
        text_to_speech("Opening Browser")
        openBrowser()
    elif inputs[0] == "create" or inputs[0] == "Create" or inputs[0] == "make" or inputs[0] == "Make" or inputs[0] == "new" or inputs[0] == "New":
        if inputs[1] == "directory" or inputs[1] == "folder" or inputs[1] == "Directory" or inputs[1] == "Folder":
            text_to_speech("Creating new directory")
            try:
                makeDirectory(inputs[2])
            except:
                makeDirectory('New Folder')
        elif inputs[1] == "file":
            text_to_speech("Creating new file")
            try:
                createFile(inputs[2], inputs[3])
            except:
                createFile('New File', 'text')
        else:
            print("Sorry, I don't understand that command.")
            text_to_speech("Sorry, I don't understand that command.")
    elif inputs[0] == "change":
        if inputs[1] == "directory":
            text_to_speech("Changing directory")
            try:
                changeDirectory(inputs[2])
            except:
                print("Sorry, I don't understand that command.")
                text_to_speech("Sorry, I don't understand that command.")
        else:
            print("Sorry, I don't understand that command.")
            text_to_speech("Sorry, I don't understand that command.")
    else:
        print("Sorry, I don't understand that command.")
        text_to_speech("Sorry, I don't understand that command.")
    main()
    


welcome = "Hi! I am your personal windows assistant. I will do whatever you say. Awaiting your command..."
print(welcome)
text_to_speech(welcome)    
main()
    




