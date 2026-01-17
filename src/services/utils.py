import math


def calculate_distance_km(
    source_lat: float,
    source_lon: float,
    target_lat: float,
    target_lon: float,
) -> float:
    """
    Calculate the great-circle distance between two geographic coordinates.

    This function uses the Haversine formula to compute the shortest distance
    over the Earth's surface between two points defined by latitude and longitude.

    :param source_lat: Latitude of the source point (degrees)
    :param source_lon: Longitude of the source point (degrees)
    :param target_lat: Latitude of the target point (degrees)
    :param target_lon: Longitude of the target point (degrees)
    :return: Distance between the two points in kilometers
    """

    # Radius of the Earth in kilometers
    earth_radius_km = 6371.0

    # Convert degrees to radians
    source_lat_rad = math.radians(source_lat)
    target_lat_rad = math.radians(target_lat)
    lat_diff_rad = math.radians(target_lat - source_lat)
    lon_diff_rad = math.radians(target_lon - source_lon)

    # Haversine formula
    haversine_value = (
        math.sin(lat_diff_rad / 2) ** 2
        + math.cos(source_lat_rad)
        * math.cos(target_lat_rad)
        * math.sin(lon_diff_rad / 2) ** 2
    )

    # Angular distance in radians
    angular_distance = 2 * math.atan2(
        math.sqrt(haversine_value),
        math.sqrt(1 - haversine_value),
    )

    # Convert angular distance to kilometers
    return earth_radius_km * angular_distance
