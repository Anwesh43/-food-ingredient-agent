from services.service_http_client import ServiceHTTPClient


class FoodIngredientService:
    def __init__(self):
        self.client = ServiceHTTPClient(
            "https://www.themealdb.com/api/json/v1/1")

    def getFoodItemsForArea(self, area: str):
        foodResp = self.client.getCall(f"filter.php?a={area}")
        return foodResp["meals"]

    def getFoodItemsForCategory(self, category: str):
        foodResp = self.client.getCall(f"filter.php?c={category}")
        return foodResp["meals"]

    def getRecipeForFood(self, foodId: str):
        foodResp = self.client.getCall(f"lookup.php?i={foodId}")
        if len(foodResp["meals"]) == 0:
            return {}
        return foodResp["meals"][0]

    def getAllCategories(self):
        foodResp = self.client.getCall("list.php?c=list")
        return foodResp["meals"]

    def getAllAreas(self):
        foodResp = self.client.getCall("list.php?a=list")

        return foodResp["meals"]
