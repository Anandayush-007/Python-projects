import pyttsx3
engine = pyttsx3.init() 
engine.say("my name is Gustavo Fring but you can call me Gus")
rate = engine.getProperty('rate')
engine.setProperty('rate', rate-10)
engine.runAndWait()