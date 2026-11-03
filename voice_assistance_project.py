#Google Text To Speech -gtts
from gtts import gTTS
import speech_recognition as sr
import playsound
from time import ctime
import os
import uuid
import smtplib
import webbrowser
#to make sure it listens
def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Start talking")
        audio=r.listen(source,phrase_time_limit=5)
    data = ""
    #Exception Handling
    try:
        data=r.recognize_google(audio,language='en-US')
        print("You said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you")
    except sr.RequestError as e:
        print("Request Failed")
    return data
listen()
#To respond back with audio
def respond(String):
    print(String)
    tts=gTTS(text=String,lang='en-US')
    tts.save("speech.mtp3")
    filename="Speech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
#respond("Hey codegnan how are you")
#start giving actions
#Virtual Assistance actions
def virtual_assistance(data):
    """give your actions"""
    if "how are you?" in data:
        listening = True
        respond("Good and doing well")
    if "show time" in data:
        listening = True
        respond(ctime())
    if "open google" in data.casefold():
        listening = True
        url="https://www.google.com/"
        webbrowser.open(url)
        respond("Google opened successfully")
    if "open google maps" in data:
        webbrowser.open('https://www.google.com/maps/search/'+data.replace("locate",""))
        result="Located"
        respond("Located{}".format(data.replace("locate","")))
    if "send an email" in data:
        listening = True
        respond("Whom should I send an email to:")
        to = listen().lower()
        edict={"ammu":"sanagasettyumamaheswari8121@gmail.com"}
        toaddr=edict[to]
        respond("What is the Subject?")
        subject = listen()
        respond("What should I tell to that person?")
        message= listen()
        content='Subject:{}\n\n{}'.format(subject,message)
        #init gmail SMTP
        mail=smtplib.SMTP('smtp.gmail.com',587)
        #identify the server
        mail.ehlo()
        mail.starttls()
        #login
        mail.login('sanagasettyumamaheswari8121@gmail.com',"cdim ywdx tpgr cowv")
        mail.sendmail("sanagasettyumamaheswari8121@gmail.com",toaddr,content)
        #enter your gmail username
        mail.close()
        respond('Email Sent')
    if "stop" in data:
        listening=False
        print("Listening Stopped")
        respond("Okay done... take care...")
    try:
        return listening
    except UnboundLocalError:
        print("Timedout")
respond("Hey Ammu...How are you?")
listening = True
while listening ==True:
    data=listen()
    listening=virtual_assistance(data)
