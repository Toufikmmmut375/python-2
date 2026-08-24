import datetime
import time
import pygame

# PURA FUNCTION KE ANDAR LENA CURRENT_TIME VAGERA 
def alarm(alarm_time):
    print(f"YOUR ALARM HAS BEEN SET AT {alarm_time}")
    is_running = True    


    while is_running:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")  # HAVE TO PASS IN A STRING ("%H:%M%S")
        print(current_time)

        if current_time == alarm_time:
            print("Wake up !!!!!")

            




        time.sleep(1)








alarm_time = input("Enter the alarm time (HH:MM:SS) :")
alarm(alarm_time) # HAVE TO PASS AN ARGUMENT , WHILE CALLING A FUNCTION