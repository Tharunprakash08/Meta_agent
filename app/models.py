from pydantic import BaseModel
from typing import List, Tuple

# -----------------------------
# Delivery Model
# -----------------------------
class Delivery(BaseModel):
    id: int
    location: Tuple[int, int]
    priority: int
    deadline: int
    completed: bool = False

# -----------------------------
# State Model
# -----------------------------
class State(BaseModel):
    vehicle_location: Tuple[int, int]
    deliveries: List[Delivery]
    remaining_capacity: int
    traffic: str
    weather: str
    current_time: int

# -----------------------------
# Action Model
# -----------------------------
class Action(BaseModel):
    next_stop_id: int

# -----------------------------
# Requests
# -----------------------------
class ResetRequest(BaseModel):
    task: str

class StepRequest(BaseModel):
    action: Action

# -----------------------------
# Response
# -----------------------------
class StepResponse(BaseModel):
    state: State
    reward: float
    done: bool