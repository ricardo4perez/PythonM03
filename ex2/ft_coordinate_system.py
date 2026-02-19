import math


def create_position(x, y, z):
    return tuple((x, y, z))


def distance_3d(p1, p2):
    return math.sqrt(
        (p2[0] - p1[0])**2 +
        (p2[1] - p1[1])**2 +
        (p2[2] - p1[2])**2
    )


def parse_coordinates(coord_str):
    try:
        parts = coord_str.split(",")
        if len(parts) != 3:
            raise ValueError("Expected 3 values separated by commas")
        x = int(parts[0])
        y = int(parts[1])
        z = int(parts[2])
        return (x, y, z)
    except Exception as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")
        return None


def ft_coordinate_system():
    print("=== Game Coordinate System ===\n")
    # 1. Create a position
    pos = create_position(10, 20, 5)
    print(f"Position created: {pos}")
    # 2. Distance from origin
    origin = (0, 0, 0)
    dist = distance_3d(origin, pos)
    print(f"Distance between {origin} and {pos}: {round(dist, 2)}\n")
    # 3. Parsing valid coordinates
    valid_str = "3,4,0"
    print(f'Parsing coordinates: "{valid_str}"')
    parsed = parse_coordinates(valid_str)
    if parsed is not None:
        print(f"Parsed position: {parsed}")
        print(f"Distance between {origin} and {parsed}: \
               {distance_3d(origin, parsed)}")
    # 4. Parsing invalid coordinates
    invalid_str = "abc,def,ghi"
    print(f'Parsing invalid coordinates: "{invalid_str}"')
    parse_coordinates(invalid_str)
    # 5. Tuple unpacking demonstration
    print("Unpacking demonstration:")
    if parsed is not None:
        x, y, z = parsed
        print(f"Player at x={x}, y={y}, z={z}")
        print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    ft_coordinate_system()
