from fastapi import FastAPI
from agent import Agent21
app = FastAPI(title="Recipe-Nutrition-Optimizer")
agent = Agent21()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
