from services.service_http_client import ServiceHTTPClient


class FoodIngredientService:
    def __init__(self):
        self.client = ServiceHTTPClient(
            "https://www.themealdb.com/api/json/v1/1")

    def getFoodItemsForArea(self, area: str):
        return self.client.getCall(f"filter.php?a={area}")

    def getFoodItemsForCategory(self, category: str):
        return self.client.getCall(f"filter.php?c={category}")

    def getIngredientsForFoodId(self, foodId: str):
        return self.client.getCall(f"lookup.php?i={foodId}")

    def getAllCategories(self):
        return self.client.getCall("list.php?c=list")

    def getAllAreas(self):
        return self.client.getCall("list.php?a=list")
