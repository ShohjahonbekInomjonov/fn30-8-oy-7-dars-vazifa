import json
from rest_framework import status
from rest_framework.test import APITestCase
from django.urls import reverse
from app.models import Menu, Restaurant, User
from app.serializers import MenuSerializer, RestaurantSerializer

class RestaurantAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="toxir", password="123456")
        token_url = reverse('login')
        response = self.client.post(token_url, data={'username': 'toxir', 'password': '123456'})
        token = response.data['auth_token']
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + token)
        # self.client.login(username="toxir", password="123456")    Session Authentication
        self.res1 = Restaurant.objects.create(name="Turkish Cafe", address="Fergana", phone="+998916027449", email="turkish@gmail.com", is_active=True, category="caf")
        self.res2 = Restaurant.objects.create(name="English Cafe", address="Tashkent", phone="+998916027449", email="english@gmail.com", is_active=False, category="caf")
        self.res3 = Restaurant.objects.create(name="German Cafe", address="Andijan", phone="+998916027449", email="german@gmail.com", is_active=True, category="caf")

    def test_get(self):
        url = reverse('restaurant-list')

        serializer = RestaurantSerializer([self.res1, self.res2, self.res3], many=True)
        # print(serializer.data)

        response = self.client.get(url)
        # print(response.status_code, response.data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_get_filter(self):
        url = reverse('restaurant-list')

        serializer = RestaurantSerializer([self.res1, self.res2, self.res3], many=True)
        response = self.client.get(url, data={'category': 'caf'})
        # print(response.data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_get_search(self):
        url = reverse('restaurant-list')
        serializer = RestaurantSerializer([self.res1, self.res2, self.res3], many=True)
        response = self.client.get(url, data={'search': "Cafe"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_get_order(self):
        url = reverse('restaurant-list')
        serializer = RestaurantSerializer([self.res2, self.res3, self.res1], many=True)
        response = self.client.get(url, data={'ordering': 'name'})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_create(self):
        url = reverse('restaurant-list')
        data = {
            'name': "Mo'hriddin osh markazi",
            "address": "Fergana",
            "phone": "+998916027449",
            "email": "muhriddin@gmail.com",
            "category": "mil"
        }
        json_data = json.dumps(data)
        response = self.client.post(url, data=json_data, content_type="application/json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(4, Restaurant.objects.all().count())
        self.assertEqual(4, response.data.get('id'))
        # print(response.data)

    def test_update(self):
        url = reverse("restaurant-detail", args=(self.res1.id,))

        data = {
            "name": self.res1.name,
            "address": "Fergana",
            "phone": self.res1.phone,
            "email": self.res1.email,
            "category": self.res1.category
        }
        response = self.client.put(url, data=json.dumps(data), content_type="application/json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.res1.refresh_from_db()
        self.assertEqual(response.data['address'], self.res1.address)

    def test_update_partial(self):
        url = reverse("restaurant-detail", args=(self.res1.id,))

        data = {
            "address": "Fergana"
        }
        response = self.client.patch(url, data=json.dumps(data), content_type="application/json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.res1.refresh_from_db()
        self.assertEqual(response.data['address'], self.res1.address)

    def test_delete(self):
        url = reverse('restaurant-detail', args=(self.res1.id,))

        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class MenuAPITestCase(APITestCase):
    def setUp(self):
        self.res = Restaurant.objects.create(name="Turkish Cafe", address="Fergana", phone="+998916027449", email="turkish@gmail.com", is_active=True, category="caf")
        self.menu1 = Menu.objects.create(name="Breakfast", description="salom1", restaurant=self.res)
        self.menu2 = Menu.objects.create(name="Lunch", description="salom2", restaurant=self.res)
        self.menu3 = Menu.objects.create(name="Dinner", description="salom3", restaurant=self.res)
    
    def test_get(self):
        url = reverse('menu-list')

        serializer = MenuSerializer([self.menu1, self.menu2, self.menu3], many=True)
        # print(serializer.data)

        response = self.client.get(url)
        # print(response.data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_get_filter(self):
        url = reverse('menu-list')
        serializer = MenuSerializer([self.menu1, self.menu2, self.menu3], many=True)
        response = self.client.get(url, data={'restaurant': 1})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)

    def test_get_search(self):
        url = reverse('menu-list')
        serializer = MenuSerializer([self.menu2, self.menu3], many=True)
        response = self.client.get(url, data={'search': 'n'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)