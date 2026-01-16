from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Employee

class EmployeeTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        response = self.client.post('/api/token/', {'username': 'testuser', 'password': 'password'})
        self.token = response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + self.token)
        
        self.employee1 = Employee.objects.create(name='John Doe', email='john@example.com', department='IT', role='Dev')
        self.employee2 = Employee.objects.create(name='Jane Smith', email='jane@example.com', department='HR', role='Manager')

    def test_list_employees(self):
        response = self.client.get('/api/employees/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
        self.assertEqual(len(response.data['results']), 2)

    def test_filter_employees(self):
        response = self.client.get('/api/employees/?department=IT')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], 'John Doe')

    def test_create_employee(self):
        data = {'name': 'New Guy', 'email': 'new@example.com', 'department': 'Sales'}
        response = self.client.post('/api/employees/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Employee.objects.count(), 3)

    def test_create_employee_duplicate_email(self):
        data = {'name': 'Duplicate', 'email': 'john@example.com'}
        response = self.client.post('/api/employees/', data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    def test_retrieve_employee(self):
        url = f'/api/employees/{self.employee1.id}/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], 'john@example.com')

    def test_retrieve_employee_404(self):
        response = self.client.get('/api/employees/999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_employee(self):
        url = f'/api/employees/{self.employee1.id}/'
        data = {'name': 'John Updated', 'email': 'john@example.com'}
        response = self.client.put(url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.employee1.refresh_from_db()
        self.assertEqual(self.employee1.name, 'John Updated')

    def test_delete_employee(self):
        url = f'/api/employees/{self.employee1.id}/'
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Employee.objects.count(), 1)

    def test_unauthenticated_access(self):
        self.client.credentials() # Remove auth
        response = self.client.get('/api/employees/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
