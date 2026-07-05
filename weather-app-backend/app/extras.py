def get_google_maps_link(latitude: float, longitude: float, location_name: str):
    return {
        "location_name": location_name,
        "google_maps_url": f"https://www.google.com/maps/search/?api=1&query={latitude},{longitude}"
    }