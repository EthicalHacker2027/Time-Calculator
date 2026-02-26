hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))
# Write your code here.
hour_now = (hour + (mins+dura)//60)%24
mins_now = (mins+dura)%60
print("The time now is=", hour_now,":",mins_now)
