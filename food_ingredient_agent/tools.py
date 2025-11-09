from services.food_ingredient_service import FoodIngredientService
import datetime
from pydantic import BaseModel
from typing import List, Dict

foodIngredientService = FoodIngredientService()


def toolExecutionWrapper(fn, name, argumentDict: Dict):
    start = datetime.datetime.now().microsecond
    print(f"Executing tool {name}")
    data = fn(**argumentDict)
    end = datetime.datetime.now().microsecond
    print(f"Executed tool {name} in {end - start}")
    return data


class FoodItem(BaseModel):
    item_id: str
    food_name: str
    food_image: str


class Ingredient(BaseModel):
    item: str
    measure: str


class FoodRecipe(BaseModel):
    item_id: str
    instructions: str
    ingredients: List[Ingredient]
    food_name: str
    food_image: str


def getFoodItemsForArea(area: str) -> List[FoodItem]:
    foodItems = []
    meals = foodIngredientService.getFoodItemsForArea(area.capitalize())
    for food in meals:
        foodItems.append(FoodItem(
            item_id=food["idMeal"], food_name=food["strMeal"], food_image=food["strMealThumb"]))
    return foodItems


def getFoodItemsForCategory(category: str) -> List[FoodItem]:
    foodItems = []
    meals = foodIngredientService.getFoodItemsForCategory(
        category.capitalize())
    for food in meals:
        foodItems.append(FoodItem(
            item_id=food["idMeal"], food_name=food["strMeal"], food_image=food["strMealThumb"]))
    return foodItems


def getRecipeForFood(foodItem: FoodItem) -> FoodRecipe:
    foodIngredients: List[Ingredient] = []
    foodRecipeDict = foodIngredientService.getRecipeForFood(
        foodId=foodItem.item_id)
    foodIngredientKey = "strIngredient"
    foodMeasureKey = "strMeasure"

    for i in range(1, 100):
        foodIngredientKeyI = f"{foodIngredientKey}{i}"
        foodMeasureKeyI = f"{foodMeasureKey}{i}"
        if foodIngredientKeyI in foodRecipeDict and foodMeasureKeyI in foodRecipeDict:
            foodIngredients.append(Ingredient(
                item=foodRecipeDict[foodIngredientKeyI], measure=foodRecipeDict[foodMeasureKeyI]))
        else:
            break

    return FoodRecipe(item_id=foodItem.item_id, instructions=foodRecipeDict["strInstructions"], ingredients=foodIngredients, food_name=foodItem.food_name, food_image=foodItem.food_image)


def getFoodItemForCategoryAndArea(areaFoodItems: List[FoodItem], categoryFoodItems: List[FoodItem]) -> List[FoodItem]:
    foodItems = []
    foodItemMap1 = {}
    for foodItem in areaFoodItems:
        foodItemMap1[foodItem.item_id] = True
    for foodItem in categoryFoodItems:
        if foodItem.item_id in foodItemMap1:
            foodItems.append(foodItem)

    return foodItems


def getFoodItemsForAreaTool(area: str) -> List[FoodItem]:
    kargs = {
        "area": area
    }
    return toolExecutionWrapper(getFoodItemsForArea, name="getFoodItemsForAreaTool", argumentDict=kargs)


def getFoodItemsForCategoryTool(category: str) -> List[FoodItem]:

    kargs = {
        "category": category
    }
    return toolExecutionWrapper(getFoodItemsForCategory, name="getFoodItemsForCategoryTool", argumentDict=kargs)


def getRecipeForFoodTool(foodItem: FoodItem) -> FoodRecipe:
    kargs = {
        "foodItem": foodItem
    }
    return toolExecutionWrapper(getRecipeForFood, name="getRecipeForFoodTool", argumentDict=kargs)


def getFoodItemForCategoryAndAreaTool(areaFoodItems: List[FoodItem], categoryFoodItems: List[FoodItem]) -> List[FoodItem]:
    kargs = {
        "areaFoodItems": areaFoodItems,
        "categoryFoodItems": categoryFoodItems,
    }
    return toolExecutionWrapper(getFoodItemForCategoryAndArea, name="getFoodItemForCategoryAndAreaTool", argumentDict=kargs)
