import time
from datetime import datetime
from picamera2 import Picamera2, Preview

picam2 = Picamera2()
preview_config = picam2.create_preview_configuration(main={"size": (800, 600)})
picam2.configure(preview_config)
picam2.start_preview(Preview.QTGL)
picam2.start()
time.sleep(2)

interval_seconds = 60
duration_minutes = 60

for i in range(duration_minutes):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"capture_{timestamp}.jpg"
    metadata = picam2.capture_file(filename)
    print(f"[{i+1}/{duration_minutes}] Saved {filename}")

    # Don't sleep after the last capture
    if i < duration_minutes - 1:
        time.sleep(interval_seconds)

picam2.close()