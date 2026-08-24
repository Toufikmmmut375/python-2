import datetime  # date time module allows us to work with date and time using our system clock


date = datetime.date(2026 , 1 , 12) #year,month,date
print(date)


today = datetime.date.today()
print(today)


time = datetime.time(11 , 30 , 7) # hours,minutes,seconds
print(time)

now = datetime.datetime.now() 
print(now)   # returns date followed by time

# TO print time only
time_now = now.strftime("%H:%M:%S") # string format time
time_date = now.strftime("%H:%M:%S %d-%m-%Y")
print(time_now)
print(time_date)

