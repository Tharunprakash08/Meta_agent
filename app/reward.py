def compute_reward(state, delivery):
    """
    Reward function between 0.0 and 1.0
    """

    # Base reward for completing a delivery
    base_reward = 0.4

    # Priority bonus (higher priority = more reward)
    priority_bonus = delivery["priority"] * 0.2

    # Deadline penalty (late delivery reduces reward)
    delay = max(0, state["current_time"] - delivery["deadline"])
    delay_penalty = min(0.5, delay * 0.02)

    # Efficiency bonus (faster completion = better)
    efficiency_bonus = max(0, 1 - (state["current_time"] / 200))

    # Final score
    reward = base_reward + priority_bonus + efficiency_bonus - delay_penalty

    # Clamp between 0 and 1
    return max(0.0, min(1.0, reward))