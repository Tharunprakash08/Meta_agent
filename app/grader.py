def grade(steps):
    total_reward = sum(step["reward"] for step in steps)
    max_possible = len(steps)

    score = total_reward / max_possible if max_possible else 0

    return max(0.0, min(1.0, score))