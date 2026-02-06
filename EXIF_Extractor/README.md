# 📸 Image EXIF GPS Extractor (Geotag Finder)

This Python script scans images in a folder, extracts **EXIF GPS (geotagging) metadata**, prints the latitude & longitude, generates a **Google Maps link**, and copies all geotagged images into a separate folder.

It’s useful for:
- Finding where photos were taken 🌍
- Organizing images with location data
- Digital forensics / photography metadata analysis
- Learning how EXIF GPS data works in Python

---

## 🧾 About the Project

Digital photos often store hidden metadata called **EXIF (Exchangeable Image File Format)**.  
When a photo is taken using a GPS-enabled camera or smartphone, the image may include:

- Latitude
- Longitude
- Direction references (N/S/E/W)

This script:
- Reads EXIF metadata from `.jpg` / `.jpeg` images
- Extracts GPS coordinates (if available)
- Converts GPS values into **decimal format**
- Prints coordinates with a clickable Google Maps URL
- Copies only GPS-enabled images into a new folder

---

## ✨ Features

- Extracts **GPSLatitude** and **GPSLongitude** from image EXIF metadata  
- Converts GPS coordinates to **decimal format**
- Prints:
  - Image filename
  - Latitude & Longitude
  - Direct Google Maps URL
- Copies images **with GPS data** into a new folder (`FoundGPS`)
- Uses `pathlib` for **Windows-safe file handling**
- Safely closes image files before copying

---

## 🛠️ Technologies Used

- Python 3.x
- Pillow (PIL)
- pathlib
- shutil
- EXIF GPS tags

---

## ⚙️ Configuration

### 1️⃣ Python Version

- Python **3.7 or higher** recommended

Check your version:
```bash
python --version```

## Install Dependencies

pip install pillow

## Configure Source & Target Paths

from pathlib import Path

source_dir = Path(r"C:\Users\YOUR_USERNAME\Pictures\Camera Roll\")
target_dir = Path(r"C:\Users\YOUR_USERNAME\Pictures\Camera Roll\FoundGPS\")

## Run the Script

python extract_gps_from_images.py


## 📂 Folder Structure

```text
Camera Roll/
│
├── image1.jpg
├── image2.jpeg
├── image3.jpg
│
└── FoundGPS/
    ├── image1.jpg
    └── image3.jpg```

## 🖥️ Sample Output	
	
FILENAME                                 | COORDINATES
------------------------------------------------------------------------------------------
IMG_20240101_153012.jpg                  | 28.613939,77.209023
   URL: https://www.google.com/maps/place/28.613939,77.209023
   [SUCCESS] Copied to FoundGPS
IMG_20240102_091530.jpg                  | No GPS Data

--- Process Complete ---
	


## Author

**Saqeeb Alam**
