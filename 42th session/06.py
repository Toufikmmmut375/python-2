import time
import datetime
import pygame

def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "Farsh Pe Khade (Audio Song)   Monica, O My Darling  Huma Qureshi, Rajkummar Rao Achint, Varun.mp3"
    is_running =  True

    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm_time:
            print("WAKE UP !")

            pygame.mixer.init()  # mixer is a module for loading and playing songs /  init() --initalizer another way to call a constructor
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():  # returns a boolean  /  use to play countinously
                time.sleep(1)
            is_running = False

        time.sleep(1)  # now time will get upadated every seconds  # current time 

if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS) : ")
    set_alarm(alarm_time)