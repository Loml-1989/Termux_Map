import subprocess
import json
import math
import sys

def get_current_location():
    try:
        result = subprocess.run(['termux-location'], capture_output=True, text=True, check=True)
        data = json.loads(result.stdout)
        return data['latitude'], data['longitude']
    except Exception as e:
        print(f"Error getting location: {e}")
        sys.exit(1)

def calculate_haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def calculate_bearing(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlon = lon2 - lon1
    x = math.sin(dlon) * math.cos(lat2)
    y = math.cos(lat1) * math.sin(lat2) - (math.sin(lat1) * math.cos(lat2) * math.cos(dlon))
    initial_bearing = math.atan2(x, y)
    return (math.degrees(initial_bearing) + 360) % 360

def get_compass_direction(bearing):
    directions = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    index = round(bearing / 45) % 8
    return directions[index]

def main():
    print("Fetching current location via termux-location...")
    current_lat, current_lon = get_current_location()
    print(f"Current Coordinates: {current_lat}, {current_lon}")

    try:
        dest_lat = float(input("Enter destination latitude: "))
        dest_lon = float(input("Enter destination longitude: "))
    except ValueError:
        print("Invalid input. Please enter numerical coordinates.")
        sys.exit(1)

    distance = calculate_haversine(current_lat, current_lon, dest_lat, dest_lon)
    bearing = calculate_bearing(current_lat, current_lon, dest_lat, dest_lon)
    direction = get_compass_direction(bearing)

    print("\n--- Navigation Info ---")
    print(f"Distance: {distance:.2f} km")
    print(f"Bearing: {bearing:.1f}° ({direction})")
    print(f"\nTo view the destination on an ASCII map, run:")
    print(f"mapscii --lat {dest_lat} --lon {dest_lon} --zoom 10")

if __name__ == "__main__":
    main()