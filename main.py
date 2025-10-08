import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification
import pyautogui
import wikipedia
import pywhatkit as pwk
import user_config


engine = pyttsx3.init()
voices=engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty("rate",170)  



def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def command():
    content=" "
    while content == " ":
        r=sr.Recognizer()
        with sr.Microphone() as source:
            print("say something!")
            audio=r.listen(source)
        try:
            content =r.recognize_google(audio,language='en-in')
            print("you said........" + content)
        except Exception as e:
            print("Please try again....")
    return content


def main_process():
    while True:
        request=command().lower()
        if "hello" in request:
            speak("Welcom,How can I help you")
        elif "play music" in request:
            speak("Play music")
            song=random.randint(1,3)
            if song==1:
                webbrowser.open("https://www.youtube.com/watch?v=jmpUP1MaQ9Q&list=RDjmpUP1MaQ9Q&start_radio=1")
            elif song==2:
                webbrowser.open("https://www.youtube.com/watch?v=MqeNYPUNzag&list=RDMqeNYPUNzag&start_radio=1&t=539s")
            elif song==3:
                webbrowser.open("https://www.youtube.com/watch?v=M7vXOK_ZKY0&list=RDM7vXOK_ZKY0&start_radio=1")
        elif "say time" in request:
            now_time=datetime.datetime.now().strftime("%H:%M")
            speak("current time is"+str(now_time))
        elif "say date" in request:
            now_time=datetime.datetime.now().strftime("%d:%m")
            speak("current date is"+str(now_time))
        elif "new task" in request:
            task=request.replace("new task","")
            task=task.strip()
            if task !="":
                speak("Adding task:"+task)
                with open("todo.txt","a") as file:
                    file.write(task+"\n")
        elif "speak task" in request:
              with open("todo.txt","r") as file:
                  speak("work we have to do today is:"+file.read())
        elif "show work"in request:
            with open("todo.txt","r") as file:
                task=file.read()
            notification.notify(
                title="Today's work",
                message=task
            )
        elif "open youtube"in request:
            webbrowser.open("www.youtube.com")
        elif "open google"in request:
            webbrowser.open("www.google.com")
        elif "open instagram"in request:
            webbrowser.open("www.instagram.com")
        elif "open linkedin"in request:
            webbrowser.open("www.linkedin.com")
        elif "open beachbuggy"in request:
            webbrowser.open("www.beachbuggy.com")
        elif "open"in request:
            query=request.replace("open","")
            pyautogui.press("super")
            pyautogui.typewrite(query)
            pyautogui.sleep(2)
            pyautogui.press("enter")
        elif "wikipedia"in request:
            request=request.replace("jarvis","")
            request=request.replace("search wikipedia","")
            result=wikipedia.summary(request,sentences=2)
            print(result)
            speak(result)
        elif "search google"in request:
            request=request.replace("jarvis","")
            request=request.replace("search google","")
            webbrowser.open("https://www.google.com/search?q="+request)
        elif "send whatsapp" in request:
            pwk.sendwhatmsg("+917385399392","Hello,How are you",5,15,30)
        elif "send email" in request:
            pwk.send_mail("prathameshgore912006@gmail.com",user_config.gmail_password,"Hello","Hello How are you","lobhasgore@9gmail.com")
            speak("Email sent...")
 

            

main_process()
