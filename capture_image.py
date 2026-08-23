import time
from datetime import datetime, timezone
from picamera2 import Picamera2, Preview
from dateutil import tz
from suntime import Sun, SunTimeException

cambridge_lat = 52.2
cambridge_lon = 0.12

sun = Sun(cambridge_lat, cambridge_lon)

today_sr = sun.get_sunrise_time()
today_ss = sun.get_sunset_time()

picam2 = Picamera2()
preview_config = picam2.create_preview_configuration(main={"size": (800, 600)})
picam2.configure(preview_config)
picam2.start_preview(Preview.QTGL)
picam2.start()
time.sleep(2)

interval_seconds = 600
current_time = datetime.now(timezone.utc)

while today_sr < current_time < today_ss:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"capture_{timestamp}.jpg"
    metadata = picam2.capture_file(filename)
    print(f"[{i+1}/{duration_minutes}] Saved {filename}")

    time.sleep(interval_seconds)

picam2.close()