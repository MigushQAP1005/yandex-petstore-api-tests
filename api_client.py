import requests
import json

class PetStoreAPI:
    """
    Класс для работы с PetStore API
    """
    
    def __init__(self):
        self.base_url = "https://petstore.swagger.io/v2"
    
    def get_pet_by_id(self, pet_id):
        """GET /pet/{petId} - найти питомца по ID"""
        response = requests.get(f"{self.base_url}/pet/{pet_id}")
        return response
    
    def create_pet(self, pet_data):
        """POST /pet - создать нового питомца"""
        headers = {'Content-Type': 'application/json'}
        response = requests.post(
            f"{self.base_url}/pet",
            data=json.dumps(pet_data),
            headers=headers
        )
        return response
    
    def update_pet(self, pet_data):
        """PUT /pet - обновить питомца"""
        headers = {'Content-Type': 'application/json'}
        response = requests.put(
            f"{self.base_url}/pet",
            data=json.dumps(pet_data),
            headers=headers
        )
        return response
    
    def delete_pet(self, pet_id):
        """DELETE /pet/{petId} - удалить питомца"""
        response = requests.delete(f"{self.base_url}/pet/{pet_id}")
        return response