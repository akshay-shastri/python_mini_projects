import time 
from plyer import notification 
import pyttsx3 
 
# Initialize text-to-speech engine 
engine = pyttsx3.init() 
 
while True:  
    notification.notify( 
        title=" Water Reminder", 
        message="Time to drink water! Stay hydrated.", 
        timeout=10 
    ) 
      
    engine.say("Time to drink water. Stay hydrated.") 
    engine.runAndWait() 

    time.sleep(2 * 60 * 60) 