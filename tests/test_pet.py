# Импортируем pytest -框架 для тестирования
import pytest
# Импортируем наш класс API клиента из папки src
from src.api_client import PetStoreAPI

# Создаем класс для тестов
class TestPetStore:
    
    # Тест №1: Получение существующего питомца
    def test_get_existing_pet(self):
        """Тест получения существующего питомца"""
        # Создаем объект API клиента
        api = PetStoreAPI()
        # Отправляем запрос получить питомца с ID=1
        response = api.get_pet_by_id(1)
        
        # Проверяем что статус ответа 200 (УСПЕХ)
        assert response.status_code == 200
        # Преобразуем ответ в словарь Python
        data = response.json()
        # Проверяем что в ответе есть поле id и оно равно 1
        assert data['id'] == 1
        # Проверяем что в ответе есть поле name
        assert 'name' in data
        # Выводим сообщение об успехе
        print("✅ GET тест пройден - питомец найден")
    
    # Тест №2: Создание и удаление питомца
    def test_create_and_delete_pet(self):
        """Тест создания и удаления питомца"""
        api = PetStoreAPI()
        
        # Шаг 1: Создаем нового питомца
        new_pet = {
            "id": 999888,           # Уникальный ID
            "name": "ЯндексПес",    # Имя питомца
            "status": "available"   # Статус
        }
        response = api.create_pet(new_pet)
        # Проверяем что создание прошло успешно
        assert response.status_code == 200
        print("✅ Питомец создан")
        
        # Шаг 2: Удаляем питомца
        response = api.delete_pet(999888)
        assert response.status_code == 200
        print("✅ Питомец удален")
        
        # Шаг 3: Проверяем что питомца больше нет
        response = api.get_pet_by_id(999888)
        assert response.status_code == 404  # 404 = Не найдено
        print("✅ Удаление подтверждено")
    
    # Тест №3: Обновление информации о питомце
    def test_update_pet(self):
        """Тест обновления питомца"""
        api = PetStoreAPI()
        
        # Создаем тестового питомца для обновления
        test_pet = {
            "id": 777666,
            "name": "Бобик",
            "status": "available"
        }
        api.create_pet(test_pet)
        print("✅ Тестовый питомец создан")
        
        # Обновляем данные питомца
        updated_pet = test_pet.copy()  # Копируем словарь
        updated_pet["name"] = "Шарик"   # Меняем имя
        updated_pet["status"] = "sold"  # Меняем статус
        
        # Отправляем запрос на обновление
        response = api.update_pet(updated_pet)
        assert response.status_code == 200
        
        # Проверяем что данные обновились
        updated_data = response.json()
        assert updated_data["name"] == "Шарик"
        assert updated_data["status"] == "sold"
        print("✅ Данные питомца обновлены")
        
        # Удаляем тестового питомца (чистим за собой)
        api.delete_pet(777666)
        print("✅ Тестовые данные удалены")
    
    # Тест №4: Попытка получить несуществующего питомца
    def test_get_nonexistent_pet(self):
        """Тест получения несуществующего питомца"""
        api = PetStoreAPI()
        # Пытаемся получить питомца с заведомо несуществующим ID
        response = api.get_pet_by_id(999999999)
        
        # Должен вернуть 404 - Не найдено
        assert response.status_code == 404
        data = response.json()
        assert 'message' in data  # Должно быть сообщение об ошибке
        print("✅ Negative test пройден - корректная обработка ошибки")