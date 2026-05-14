import requests
from utils.config import Config

class ApiHelper:
    def __init__(self):
        self.base_url = Config.API_BASE_URL
        self.headers = {'Content-Type': 'application/json'}
        self.access_token = None
        self.refresh_token = None
        self.user = None

    def _get_auth_headers(self):
        headers = self.headers.copy()
        if self.access_token:
            headers['Authorization'] = self.access_token
        return headers

    def register(self, email, password, name):
        url = f"{self.base_url}/auth/register"
        payload = {"email": email, "password": password, "name": name}
        response = requests.post(url, json=payload, headers=self.headers)
        response.raise_for_status()
        data = response.json()
        
        self.user = {'email': email, 'password': password, 'name': name}
        self.access_token = data['accessToken']
        self.refresh_token = data['refreshToken']
        
        return {
            'user': self.user,
            'accessToken': self.access_token,
            'refreshToken': self.refresh_token
        }

    def login(self, email, password):
        url = f"{self.base_url}/auth/login"
        payload = {"email": email, "password": password}
        response = requests.post(url, json=payload, headers=self.headers)
        response.raise_for_status()
        data = response.json()
        
        self.user = {'email': email, 'password': password}
        self.access_token = data['accessToken']
        self.refresh_token = data['refreshToken']
        return data

    def logout(self):
        if not self.refresh_token:
            return {"success": False}
        url = f"{self.base_url}/auth/logout"
        payload = {"token": self.refresh_token}
        # Для logout часто требуется токен в body, но заголовок Authorization тоже может понадобиться
        headers = self._get_auth_headers() 
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        self.access_token = None
        self.refresh_token = None
        return response.json()

    def get_user_info(self):
        url = f"{self.base_url}/auth/user"
        response = requests.get(url, headers=self._get_auth_headers())
        response.raise_for_status()
        return response.json()

    def delete_user(self):
        url = f"{self.base_url}/auth/user"
        response = requests.delete(url, headers=self._get_auth_headers())
        response.raise_for_status()
        return response.json()

    def get_ingredients(self):
        url = f"{self.base_url}/ingredients"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        data = response.json()
        return data.get('data', [])

    def create_order(self, ingredients):
        if not self.access_token:
            raise Exception("Требуется авторизация для создания заказа")
        url = f"{self.base_url}/orders"
        payload = {"ingredients": ingredients}
        response = requests.post(url, json=payload, headers=self._get_auth_headers())
        response.raise_for_status()
        return response.json()
    
    def get_ingredient_ids_by_type(self, ingredient_type: str, count: int = 1) -> list:
        ingredients = self.get_ingredients()
        filtered = [ing['_id'] for ing in ingredients if ing['type'] == ingredient_type]
        if not filtered:
            raise ValueError(f"Не найдены ингредиенты типа '{ingredient_type}'")
        return filtered[:count]