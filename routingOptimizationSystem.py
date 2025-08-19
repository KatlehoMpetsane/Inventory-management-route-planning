import googlemaps
from geopy.distance import great_circle
import random
import time

# Initialize Google Maps client
gmaps = googlemaps.Client(key='AIzaSyCXDSgojmnY58ju5i6JQI2PLlDNstpt2NQ')

# Function to get the route data from Google Maps API
def get_route(origin, destination, waypoints):
    """
    Fetches routes from Google Maps API with traffic information.
    
    Parameters:
    origin (str): Starting point of the route.
    destination (str): Final destination of the route.
    waypoints (list): Intermediate stops (optional).
    
    Returns:
    dict: A route with traffic data or None if no route is found.
    """
    try:
        directions_result = gmaps.directions(
            origin, destination, waypoints=waypoints,
            mode="driving", departure_time="now",
            traffic_model="best_guess"
        )
        if directions_result:
            return directions_result[0]  # Return the first route
        else:
            print(f"No route found for {origin} to {destination}")
            return None
    except googlemaps.exceptions.ApiError as e:
        print(f"API error: {e}")
        return None

# Example usage with valid locations
origins = ["1600 Amphitheatre Parkway, Mountain View, CA", "Times Square, New York, NY"]
destinations = ["1 Infinite Loop, Cupertino, CA", "Empire State Building, New York, NY"]

# Continue using the rest of the genetic algorithm logic as before
