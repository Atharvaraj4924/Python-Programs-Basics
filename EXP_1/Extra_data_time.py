import datetime 

today = datetime.date.today()
print("Today's date is:", today)

current_time= datetime.datetime.now().strftime("%H:%M:%S")
print(current_time)