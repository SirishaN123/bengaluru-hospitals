import requests
import time

API_KEY = "YOUR_GOOGLE_API_KEY"

def fetch_hospitals(lat, lng, radius=30000):
    url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"

    params = {
        "location": f"{lat},{lng}",
        "radius": radius,
        "type": "hospital",
        "key": API_KEY
    }

    hospitals = set()

    while True:
        data = requests.get(url, params=params).json()

        for place in data.get("results", []):
            hospitals.add(place["name"])

        if "next_page_token" in data:
            time.sleep(2)
            params = {
                "pagetoken": data["next_page_token"],
                "key": API_KEY
            }
        else:
            break

    return hospitals


urban = fetch_hospitals(12.9716, 77.5946)
rural = fetch_hospitals(13.2846, 77.6070)

all_hospitals = urban.union(rural)

print("Total hospitals:", len(all_hospitals))
for h in sorted(all_hospitals):
    print(h)
