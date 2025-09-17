import time
import random
from datetime import datetime

# -----------------------------
# CONSTANT INPUTS
# -----------------------------
GPS_SENSOR = "GPS Module"
TEMP_SENSOR = "Canopy Temperature Sensor"
RTC = "Real-Time Clock"
BATTERY = "12V Battery"
SOLAR = "Solar Panel"
COOLING_FAN = "Cooling Fan"
STORAGE = "local_data.csv"
CLOUD = "IoT Cloud Platform"

# -----------------------------
# CONSTANT OUTPUTS
# -----------------------------
DATA_LOG = "CSV Data File"
CLOUD_UPLOAD = "Cloud Database"
ALERT = "Over-speed/Over-temp Alert"
DISPLAY = "Web/Mobile Dashboard"

# -----------------------------
# CONFIGURABLE LIMITS
# -----------------------------
SPEED_LIMIT = 60.0   # km/h
TEMP_LIMIT = 35.0    # Celsius

# -----------------------------
# MOCK SENSOR READERS (replace with actual libraries)
# -----------------------------
def read_gps():
    """Mock GPS reading: return lat, lon, speed"""
    lat = round(13.7563 + random.uniform(-0.01, 0.01), 6)
    lon = round(100.5018 + random.uniform(-0.01, 0.01), 6)
    speed = round(random.uniform(0, 100), 2)  # km/h
    return lat, lon, speed

def read_temperature():
    """Mock canopy temperature sensor"""
    return round(random.uniform(20, 45), 2)  # Celsius

def read_rtc():
    """RTC timestamp"""
    return datetime.utcnow().isoformat()

# -----------------------------
# DATA STORAGE & CLOUD MOCK
# -----------------------------
def write_to_csv(filename, record):
    with open(filename, "a") as f:
        f.write(",".join(map(str, record)) + "\n")

def upload_to_cloud(record):
    """Mock cloud upload"""
    print(f"[CLOUD UPLOAD] {record}")

# -----------------------------
# ALERT SYSTEM
# -----------------------------
def send_alert(message):
    print(f"[ALERT] {message}")

# -----------------------------
# MAIN LOOP
# -----------------------------
def main():
    print("🚀 Raspberry Pi Zero 2W Tracking System Starting...")
    time.sleep(1)

    while True:
        # Step 1: Collect Data
        lat, lon, speed = read_gps()
        temp = read_temperature()
        timestamp = read_rtc()

        record = [timestamp, lat, lon, speed, temp]

        # Step 2: Save locally
        write_to_csv(STORAGE, record)

        # Step 3: Mock Cloud connectivity (always true here)
        upload_to_cloud(record)

        # Step 4: Check thresholds
        if speed > SPEED_LIMIT:
            send_alert(f"Over-speed detected! Speed={speed} km/h")
        if temp > TEMP_LIMIT:
            send_alert(f"Over-temperature detected! Temp={temp} °C")

        # Step 5: Show output (Display/Dashboard simulation)
        print(f"[DISPLAY] {timestamp} | Lat={lat}, Lon={lon}, Speed={speed} km/h, Temp={temp} °C")

        time.sleep(5)  # wait 5s before next cycle

if __name__ == "__main__":
    main()
