import random
from app.tasks import get_task
from app.reward import compute_reward

class DeliverySimulator:
    def __init__(self):
        self.state = None

    # -------------------------
    # RESET ENVIRONMENT
    # -------------------------
    def reset(self, task):
        self.state = get_task(task)
        return self.state

    # -------------------------
    # GET CURRENT STATE
    # -------------------------
    def get_state(self):
        return self.state

    # -------------------------
    # DISTANCE FUNCTION
    # -------------------------
    def distance(self, a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # -------------------------
    # TRAFFIC FACTOR
    # -------------------------
    def traffic_factor(self):
        return {
            "low": 1,
            "medium": 1.5,
            "high": 2
        }.get(self.state["traffic"], 1)

    # -------------------------
    # WEATHER FACTOR
    # -------------------------
    def weather_factor(self):
        return {
            "clear": 1,
            "rain": 1.3,
            "storm": 1.8
        }.get(self.state["weather"], 1)

    # -------------------------
    # STEP FUNCTION
    # -------------------------
    def step(self, next_stop_id):

        # find delivery
        delivery = next(
            (d for d in self.state["deliveries"] if d["id"] == next_stop_id),
            None
        )

        if delivery is None:
            return {
                "state": self.state,
                "reward": 0.0,
                "done": False
            }

        # calculate distance
        dist = self.distance(
            self.state["vehicle_location"],
            delivery["location"]
        )

        # time calculation
        time_cost = dist * self.traffic_factor() * self.weather_factor()

        # update state
        self.state["current_time"] += int(time_cost)
        self.state["vehicle_location"] = delivery["location"]

        # mark complete
        if not delivery["completed"]:
            delivery["completed"] = True
            self.state["remaining_capacity"] -= 1

        # compute reward
        reward = compute_reward(self.state, delivery)

        # check done
        done = all(d["completed"] for d in self.state["deliveries"])

        return {
            "state": self.state,
            "reward": reward,
            "done": done
        }