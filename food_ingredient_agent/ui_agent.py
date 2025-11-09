import chainlit as cl
from agent import runSync
from services.food_ingredient_service import FoodIngredientService
import requests
fis = FoodIngredientService()


# @cl.on_chat_start
# async def onChatStart():
#     await cl.Message(
#         content="I will help you with recipe for food from an area and of a category").send()


@cl.on_message
async def onMessage(message: cl.Message):
    content = message.content
    output = runSync(content)
    print("Output", output)
    await cl.Message(content=output).send()


@cl.set_starters
async def setStarters():
    categories = fis.getAllCategories()
    starters = []
    for category in categories:
        cat = category["strCategory"]
        starters.append(cl.Starter(
            label=cat, message=f"Please provide a recipe for a food item fro {cat} category which requires less ingredients", icon="/public/food.png"))

    return starters
