from machine import Pin, SPI
from mfrc522 import MFRC522
import time
import network
import ntptime

# =========================
# Wi-Fi Configuration
# =========================
WIFI_SSID = "HONOR 400 Pro"
WIFI_PASSWORD = "123456789  "

# =========================
# RFID Setup
# =========================
spi = SPI(1, baudrate=1000000, polarity=0, phase=0,
          sck=Pin(18), mosi=Pin(23), miso=Pin(19))

rdr = MFRC522(spi=spi, gpioRst=Pin(22), gpioCs=Pin(16))

# =========================
# Buzzer Setup
# =========================
buzzer = Pin(4, Pin.OUT)
buzzer.value(0)

# =========================
# Student Database
# =========================
students = {
    "123456789": {
        "name": "Student Name",
        "student_id": "123456",
        "major": "Computer Science"
    },

    "24313498255232": {
        "name": "Kuy Tehchhcay",
        "student_id": "2024431",
        "major": "Computer Science"
    }
}
# =========================
# Wi-Fi Connection
# =========================
wifi = network.WLAN(network.STA_IF)

try:
    wifi.active(False)
    time.sleep(1)
    wifi.active(True)
    time.sleep(1)

    print("Connecting to Wi-Fi...")
    wifi.connect(WIFI_SSID, WIFI_PASSWORD)

    for _ in range(20):
        if wifi.isconnected():
            break
        time.sleep(1)

except Exception as e:
    print("Wi-Fi error:", e)

if wifi.isconnected():
    print("Wi-Fi connected!")
    print("IP address:", wifi.ifconfig()[0])

    # Synchronize time
    try:
        ntptime.settime()
        print("Time synchronized!")
    except Exception as e:
        print("Time synchronization failed:", e)
else:
    print("Wi-Fi connection failed!")

# =========================
# Timestamp Function
# =========================
def get_timestamp():
    try:
        # NTP time is UTC; convert to Cambodia UTC+7
        t = time.localtime(time.time() + 7 * 3600)

        return "{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}".format(
            t[0], t[1], t[2], t[3], t[4], t[5]
        )
    except Exception as e:
        print("Timestamp error:", e)
        return "Time unavailable"

# =========================
# Attendance System
# =========================
print("\nSmart RFID Attendance System")
print("Scan your card...\n")

print("UID,Name,StudentID,Major,DateTime")

while True:
    (stat, tag_type) = rdr.request(rdr.REQIDL)

    if stat == rdr.OK:
        (stat, uid) = rdr.anticoll()

        if stat == rdr.OK:
            uid_str = "".join([str(i) for i in uid])

            print("UID:", uid_str)

            if uid_str in students:
                student = students[uid_str]
                timestamp = get_timestamp()

                # 1 millisecond beep
                buzzer.value(1)
                time.sleep_ms(100)
                buzzer.value(0)

                print("Access Granted")
                print("Name:", student["name"])
                print("Student ID:", student["student_id"])
                print("Major:", student["major"])
                print("DateTime:", timestamp)

                # CSV attendance record
                csv_record = "{},{},{},{},{}".format(
                    uid_str,
                    student["name"],
                    student["student_id"],
                    student["major"],
                    timestamp
                )

                print("ATTENDANCE CSV:")
                print(csv_record)

            else:
                print("Unknown Card")

                # 1 millisecond beep
                buzzer.value(1)
                time.sleep_ms(300)
                buzzer.value(0)

            print("----------------------------")
            time.sleep(2)
