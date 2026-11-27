## Group-2-lab-5 Smart RFID Attendance System with Cloud & SD Logging

## Project Overview

This project is an RFID-based attendance system built using an ESP32 and MicroPython. The system reads RFID cards, identifies students using a predefined student database, records attendance with a timestamp, and provides feedback through a buzzer.

The project is designed to support local SD card logging and cloud storage using Firebase Firestore.

## Hardware Components

- ESP32
- RFID-RC522 module
- Buzzer
- SD card module (planned for attendance storage)

  ### Components setup
![setup](Components.jpg)

## Software & Technologies

- MicroPython
- Thonny IDE
- RFID/MFRC522 driver
- Firebase Firestore (cloud integration)

## Features

- Reads RFID card UID.
- Matches the UID with a predefined student database.
- Generates a date and time timestamp.
- Provides buzzer feedback for valid and invalid cards.
- Prepares attendance records in CSV format.
- Designed for SD card storage.
- Designed for cloud attendance storage using Firestore.

## System Flowchart

![Flowchart](Flowchart.png)

## Attendance Record Format

The attendance record is intended to use the following format:

`UID, Name, StudentID, Major, DateTime`

## Project Limitations

- SD card logging has not been physically tested because an SD card was unavailable during development.
- Cloud integration and testing should be documented according to the actual implementation status.

## Repository Contents

- `main.py` - Main RFID attendance system program.
- `sdcard.py` - MicroPython SD card driver.
- `flowchart.md` - System flowchart.
- `attendance.csv` - Sample attendance data, if included.
- `screenshots/` - Project screenshots.

## Demo Video

Watch the project demonstration here:

[Watch the Smart RFID Attendance System Demo on YouTube](https://youtube.com/shorts/ufpZFvNb5Aw?si=anOIJ-RPONofb-AP)
