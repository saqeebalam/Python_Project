import os
import shutil
from pathlib import Path
from PIL import Image
from PIL.ExifTags import GPSTAGS

def convert_to_degrees(value):
    """Safely converts EXIF GPS tuples to decimal."""
    try:
        d = float(value[0])
        m = float(value[1])
        s = float(value[2])
        return d + (m / 60.0) + (s / 3600.0)
    except:
        return float(value)

def get_coords(image_path):
    try:
        # Using 'with' ensures the file is CLOSED before we try to copy it
        with Image.open(image_path) as img:
            exif = img.getexif()
            gps_info = exif.get_ifd(34853) 
            
            if not gps_info:
                return None

            gps_data = {GPSTAGS.get(key, key): val for key, val in gps_info.items()}
            
            lat = convert_to_degrees(gps_data['GPSLatitude'])
            if gps_data.get('GPSLatitudeRef') != 'N': lat = -lat

            lon = convert_to_degrees(gps_data['GPSLongitude'])
            if gps_data.get('GPSLongitudeRef') != 'E': lon = -lon

            return f"{lat:.6f},{lon:.6f}"
    except Exception:
        return None

# --- USE PATHLIB FOR WINDOWS RELIABILITY ---
source_dir = Path(r"C:\\Users\\91985\\Pictures\\Camera Roll\\")
target_dir = Path(r"C:\\Users\\91985\\Pictures\\Camera Roll\\FoundGPS\\")

# Create target folder
target_dir.mkdir(parents=True, exist_ok=True)

print(f"{'FILENAME':<40} | {'COORDINATES'}")
print("-" * 90)

# Iterate through files
for file_path in source_dir.glob("*"):
    if file_path.suffix.lower() in [".jpg", ".jpeg"]:
        coords = get_coords(file_path)
        
        if coords:
            # .name preserves exact filename with underscores
            print(f"{file_path.name:<40} | {coords}")
            print(f"   URL: https://www.google.com/maps/place/{coords}")
            
            try:
                # Copying using Path objects
                shutil.copy2(file_path, target_dir / file_path.name)
                print(f"   [SUCCESS] Copied to FoundGPS")
            except Exception as e:
                print(f"   [ERROR] Copy failed: {e}")
        else:
            print(f"{file_path.name:<40} | No GPS Data")

print("\n--- Process Complete ---")
