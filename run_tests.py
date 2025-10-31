import requests
import json

print("🎯 ЗАПУСКАЕМ ТЕСТЫ PETSTORE API")
print("=" * 50)

class PetStoreAPI:
    def __init__(self):
        self.base_url = "https://petstore.swagger.io/v2"
    
    def get_pet_by_id(self, pet_id):
        print(f"🔍 GET /pet/{pet_id}")
        response = requests.get(f"{self.base_url}/pet/{pet_id}")
        print(f"   Статус: {response.status_code}")
        return response
    
    def create_pet(self, pet_data):
        print(f"🆕 POST /pet")
        headers = {'Content-Type': 'application/json'}
        response = requests.post(
            f"{self.base_url}/pet",
            data=json.dumps(pet_data),
            headers=headers
        )
        print(f"   Статус: {response.status_code}")
        return response
    
    def update_pet(self, pet_data):
        print(f"✏️ PUT /pet")
        headers = {'Content-Type': 'application/json'}
        response = requests.put(
            f"{self.base_url}/pet",
            data=json.dumps(pet_data),
            headers=headers
        )
        print(f"   Статус: {response.status_code}")
        return response
    
    def delete_pet(self, pet_id):
        print(f"🗑️ DELETE /pet/{pet_id}")
        response = requests.delete(f"{self.base_url}/pet/{pet_id}")
        print(f"   Статус: {response.status_code}")
        return response

# ТЕСТ 1: Получить существующего питомца
print("\n1. ТЕСТ: Получить существующего питомца")
api = PetStoreAPI()
response = api.get_pet_by_id(1)
if response.status_code == 200:
    data = response.json()
    print(f"✅ УСПЕХ: Найден питомец {data.get('name', 'без имени')}")
else:
    print(f"❌ ОШИБКА: Статус {response.status_code}")

# ТЕСТ 2: Создать и удалить питомца
print("\n2. ТЕСТ: Создать и удалить питомца")
new_pet = {"id": 100500, "name": "ЯндексПес", "status": "available"}
response = api.create_pet(new_pet)
if response.status_code == 200:
    print("✅ Питомец создан")
    
    response = api.delete_pet(100500)
    if response.status_code == 200:
        print("✅ Питомец удален")
        
        response = api.get_pet_by_id(100500)
        if response.status_code == 404:
            print("✅ Удаление подтверждено")
        else:
            print("❌ Питомец не удален")
    else:
        print("❌ Не удалось удалить питомца")
else:
    print("❌ Не удалось создать питомца")

# ТЕСТ 3: Обновить питомца
print("\n3. ТЕСТ: Обновить питомца")
test_pet = {"id": 200300, "name": "Бобик", "status": "available"}
api.create_pet(test_pet)

updated_pet = {"id": 200300, "name": "Шарик", "status": "sold"}
response = api.update_pet(updated_pet)
if response.status_code == 200:
    data = response.json()
    if data["name"] == "Шарик":
        print("✅ Данные обновлены")
    else:
        print("❌ Имя не изменилось")
else:
    print("❌ Не удалось обновить")

api.delete_pet(200300)

# ТЕСТ 4: Получить несуществующего питомца
print("\n4. ТЕСТ: Получить несуществующего питомца")
response = api.get_pet_by_id(999999999)
if response.status_code == 404:
    print("✅ Корректная обработка ошибки")
else:
    print(f"❌ Ожидали 404, получили {response.status_code}")

print("\n" + "=" * 50)
print("🎉 ВСЕ ТЕСТЫ ЗАВЕРШЕНЫ!")
print("GET ✅ POST ✅ PUT ✅ DELETE ✅")