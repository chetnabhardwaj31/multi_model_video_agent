from fastapi import FastAPI
from multi_model_video_agent.agents.orchestrator import run_video_agent

app = FastAPI(title='Multi Model Video Agent')

@app.post('/generate')
async def generate_video(prompt: str):
    return await run_video_agent(prompt)
