import time
import webbrowser

n = 0

print("This started" + time.ctime())
while n < 3:
    time.sleep(10)
    webbrowser.open("https://www.youtube.com/watch?v=RvnkAtWcKYg&list=RDRvnkAtWcKYg&index=1")
    n += 1
