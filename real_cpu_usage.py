import psutil
print(psutil.cpu_times())

treshold=float(input("enter the treshold:"))
for i in range(5):
    if psutil.cpu_percent(interval=1) > treshold:
        print("cpu is unhealthy")
    else:
        print("cpu healthy")
