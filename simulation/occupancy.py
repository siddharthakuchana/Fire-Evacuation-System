# Occupancy data and room locations
rooms = {
    "Room1": {
        "occupancy": 8,
        "location": (0, 0)
    },
    "Room2": {
        "occupancy": 15,
        "location": (5, 0)
    },
    "Room3": {
        "occupancy": 4,
        "location": (5, 5)
    }
}

def get_highest_priority_room():
    # Sort rooms by occupancy in descending order
    sorted_rooms = sorted(rooms.items(), key=lambda x: x[1]["occupancy"], reverse=True)
    return sorted_rooms[0]
