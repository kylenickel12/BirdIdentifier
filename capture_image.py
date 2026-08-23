import time
from datetime import datetime, timezone
from picamera2 import Picamera2
from dateutil import tz
from suntime import Sun, SunTimeException
import os

directory = "/home/kylen/Developer/BirdIdentifier/Images"
os.chdir(directory)

cambridge_lat = 52.2
cambridge_lon = 0.12

sun = Sun(cambridge_lat, cambridge_lon)

today_sr = sun.get_sunrise_time()
today_ss = sun.get_sunset_time()

if datetime.now(timezone.utc) < today_sr:
    wait_seconds = (today_sr - now).total_seconds()
    time.sleep(wait_seconds)

picam2 = Picamera2()
config = picam2.create_still_configuration(main={"size": (800, 600)})
picam2.configure(config)
picam2.start()
time.sleep(2)

interval_seconds = 600
current_time = datetime.now(timezone.utc)

while today_sr < current_time < today_ss:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"capture_{timestamp}.jpg"
    picam2.capture_file(filename)
    print(f"Saved {filename}")
    current_time = datetime.now(timezone.utc)

    time.sleep(interval_seconds)

picam2.close()