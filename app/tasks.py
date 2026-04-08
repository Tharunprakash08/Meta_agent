def base_state():
    return {
        "vehicle_location": (0, 0),
        "remaining_capacity": 5,
        "current_time": 0
    }

# -------------------------
# EASY TASK
# -------------------------
def easy():
    s = base_state()
    s.update({
        "traffic": "low",
        "weather": "clear",
        "deliveries": [
            {"id": 1, "location": (2, 3), "priority": 1, "deadline": 50, "completed": False},
            {"id": 2, "location": (5, 1), "priority": 1, "deadline": 60, "completed": False}
        ]
    })
    return s

# -------------------------
# MEDIUM TASK
# -------------------------
def medium():
    s = base_state()
    s.update({
        "traffic": "medium",
        "weather": "clear",
        "deliveries": [
            {"id": 1, "location": (3, 5), "priority": 2, "deadline": 60, "completed": False},
            {"id": 2, "location": (6, 2), "priority": 1, "deadline": 80, "completed": False},
            {"id": 3, "location": (1, 7), "priority": 3, "deadline": 50, "completed": False}
        ]
    })
    return s

# -------------------------
# HARD TASK
# -------------------------
def hard():
    s = base_state()
    s.update({
        "traffic": "high",
        "weather": "rain",
        "deliveries": [
            {"id": 1, "location": (4, 4), "priority": 3, "deadline": 40, "completed": False},
            {"id": 2, "location": (8, 2), "priority": 2, "deadline": 70, "completed": False},
            {"id": 3, "location": (2, 9), "priority": 1, "deadline": 90, "completed": False},
            {"id": 4, "location": (7, 7), "priority": 3, "deadline": 60, "completed": False}
        ]
    })
    return s

# -------------------------
# TASK SELECTOR
# -------------------------
def get_task(name):
    tasks = {
        "easy": easy,
        "medium": medium,
        "hard": hard
    }

    if name not in tasks:
        raise ValueError(f"Invalid task: {name}")

    return tasks[name]()