from tools import getFoodItemsForAreaTool, getFoodItemsForCategoryTool, getRecipeForFoodTool, getFoodItemForCategoryAndAreaTool
import time

areaFoodItems = getFoodItemsForAreaTool("Indian")
categoryFoodItems = getFoodItemsForCategoryTool("Chicken")
areaCategoryFoodItems = getFoodItemForCategoryAndAreaTool(
    areaFoodItems=areaFoodItems, categoryFoodItems=categoryFoodItems)

print(areaCategoryFoodItems)
for foodItem in areaCategoryFoodItems:
    foodRecipe = getRecipeForFoodTool(foodItem)
    print(foodRecipe.food_name)
    print(foodRecipe.instructions)
    print(foodRecipe.ingredients)
    time.sleep(2)
