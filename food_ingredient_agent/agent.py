from pydantic_ai import Agent
from tools import getFoodItemsForAreaTool, getFoodItemsForCategoryTool, getRecipeForFoodTool, getFoodItemForCategoryAndAreaTool, Ingredient
import sys
import time
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import List

load_dotenv()

SYSTEM_PROMPT = """
You are an expert food ingredient agent which will help users give food recipe for a cateogry popular in an area which requires less ingredient. 
You are provided with below tools
## `getFoodItemsForAreaTool`
Get food items for an area
## `getFoodItemsForCategoryTool`
Get food items for category
## `getFoodItemForCategoryAndAreaTool`
Get food items common to both area and category
## `getRecipeForFoodTool`
Get food recipe for a food item
"""


class AgentResult(BaseModel):
    instructions: str
    ingredients: List[Ingredient]
    image: str


agent = Agent(model="ollama:qwen3:8b", system_prompt=SYSTEM_PROMPT,
              tools=[getFoodItemsForAreaTool, getFoodItemsForCategoryTool, getRecipeForFoodTool, getFoodItemForCategoryAndAreaTool])


def runSync(message: str):
    result = agent.run_sync(message)
    print(result.all_messages())
    return result.output


if len(sys.argv) >= 2:
    output = runSync(" ".join(sys.argv[2:]))
    for token in output.split():
        print(token, end=' ')
        time.sleep(0.1)
