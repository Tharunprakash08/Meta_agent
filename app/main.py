from fastapi import FastAPI
from app.models import ResetRequest, StepRequest
from app.simulator import DeliverySimulator

# ✅ THIS is what uvicorn is looking for
app = FastAPI()

# Initialize environment
env = DeliverySimulator()

@app.post("/reset")
def reset(req: ResetRequest):
    state = env.reset(req.task)
    return {"state": state}

@app.post("/step")
def step(req: StepRequest):
    result = env.step(req.action.next_stop_id)
    return result

@app.get("/state")
def state():
    return {"state": env.get_state()}