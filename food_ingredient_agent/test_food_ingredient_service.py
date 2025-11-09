from services.food_ingredient_service import FoodIngredientService
import time

fis = FoodIngredientService()

print("get all cattegories")
time.sleep(1)
print(fis.getAllCategories())
time.sleep(1)
print("Get All Areas")
time.sleep(1)
print(fis.getAllAreas())
time.sleep(1)
print("All indian foods")
time.sleep(1)
print(fis.getFoodItemsForArea("Indian"))
time.sleep(1)
print("Ingredient for 52964")
time.sleep(1)
print(fis.getRecipeForFood("52964"))
time.sleep(1)
print("All chicken foods")
time.sleep(1)
print(fis.getFoodItemsForCategory("chicken"))
