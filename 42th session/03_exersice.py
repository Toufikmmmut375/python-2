import datetime


target_date_time = datetime.datetime(2023 , 1 , 1, 10 , 31 ,0) # year,date,month -- hour minitues-seconds
curerent_date_time = datetime.datetime.now()


if target_date_time < curerent_date_time:
    print("target date has been passed")

else:
    print("target date and time has not passed")