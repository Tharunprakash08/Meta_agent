# AI Delivery Routing OpenEnv

## Features
- Real-world delivery simulation
- Traffic + weather + deadlines
- Reward-based evaluation
- OpenEnv compliant

## Run Locally

### Start API
uvicorn app.main:app --host 0.0.0.0 --port 7860

### Run agent
export API_BASE_URL=http://localhost:7860
export MODEL_NAME=gpt-4o-mini

python inference.py

## Tasks
- easy
- medium
- hard

## Logs
[START]
[STEP]
[END]

## Deployment
- HuggingFace Spaces ready
- Docker supported