time = '1h 45m,360s,25m,30m 120s,2h 60s'
min = 0
new_time=time.replace(',', ' ')
time_list=new_time.split(' ')
for time in time_list:
     if 'h' in time:
          hours = int(time.replace('h', ''))
          min =min + hours * 60
     if 'm' in time:
          minuts = int(time.replace('m', ''))
          min +=minuts 
     if 's' in time:
          seconds = int(time.replace('s', ''))
          min +=seconds//60 
print(min)