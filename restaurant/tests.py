from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from decimal import Decimal
from datetime import date
from .models import MenuItem, Booking


class MenuItemModelTest(TestCase):
    """Test cases for the MenuItem model"""

    def setUp(self):
        self.menu_item = MenuItem.objects.create(
            dish="Pasta Carbonara", price=Decimal("12.99"), inventory=25
        )

    def test_menu_item_creation(self):
        """Test that a menu item can be created"""
        self.assertEqual(self.menu_item.dish, "Pasta Carbonara")
        self.assertEqual(self.menu_item.price, Decimal("12.99"))
        self.assertEqual(self.menu_item.inventory, 25)

    def test_menu_item_str(self):
        """Test the string representation of MenuItem"""
        expected_str = "Pasta Carbonara : 12.99"
        self.assertEqual(str(self.menu_item), expected_str)


class BookingModelTest(TestCase):
    """Test cases for the Booking model"""

    def setUp(self):
        self.booking = Booking.objects.create(
            name="John Doe", no_of_guests=4, booking_date=date(2026, 2, 10)
        )

    def test_booking_creation(self):
        """Test that a booking can be created"""
        self.assertEqual(self.booking.name, "John Doe")
        self.assertEqual(self.booking.no_of_guests, 4)
        self.assertEqual(self.booking.booking_date, date(2026, 2, 10))

    def test_booking_str(self):
        """Test the string representation of Booking"""
        self.assertEqual(str(self.booking), "John Doe")


class MenuItemAPITest(TestCase):
    """Test cases for Menu Item API endpoints"""

    def setUp(self):
        self.client = APIClient()
        self.menu_item_data = {"dish": "Greek Salad", "price": "8.99", "inventory": 30}
        self.menu_item = MenuItem.objects.create(
            dish="Bruschetta", price=Decimal("5.99"), inventory=15
        )

    def test_get_all_menu_items(self):
        """Test retrieving all menu items"""
        response = self.client.get("/api/menu/items")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_single_menu_item(self):
        """Test retrieving a single menu item"""
        response = self.client.get(f"/api/menu/items/{self.menu_item.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["dish"], "Bruschetta")

    def test_create_menu_item(self):
        """Test creating a new menu item"""
        response = self.client.post(
            "/api/menu/items", self.menu_item_data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MenuItem.objects.count(), 2)
        self.assertEqual(response.data["dish"], "Greek Salad")

    def test_update_menu_item(self):
        """Test updating a menu item"""
        updated_data = {"dish": "Bruschetta Updated", "price": "6.99", "inventory": 20}
        response = self.client.put(
            f"/api/menu/items/{self.menu_item.id}", updated_data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.menu_item.refresh_from_db()
        self.assertEqual(self.menu_item.dish, "Bruschetta Updated")

    def test_partial_update_menu_item(self):
        """Test partially updating a menu item (PATCH)"""
        partial_data = {"price": "7.99"}
        response = self.client.patch(
            f"/api/menu/items/{self.menu_item.id}", partial_data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.menu_item.refresh_from_db()
        self.assertEqual(self.menu_item.price, Decimal("7.99"))
        self.assertEqual(self.menu_item.dish, "Bruschetta")  # Other fields unchanged

    def test_delete_menu_item(self):
        """Test deleting a menu item"""
        response = self.client.delete(f"/api/menu/items/{self.menu_item.id}")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(MenuItem.objects.count(), 0)


class BookingAPITest(TestCase):
    """Test cases for Booking API endpoints"""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username="testuser", password="testpass123"
        )
        self.client.force_authenticate(user=self.user)

        self.booking_data = {
            "name": "Jane Smith",
            "no_of_guests": 6,
            "booking_date": "2026-02-15",
        }
        self.booking = Booking.objects.create(
            name="Alice Johnson", no_of_guests=2, booking_date=date(2026, 2, 12)
        )

    def test_get_all_bookings_authenticated(self):
        """Test retrieving all bookings with authentication"""
        response = self.client.get("/api/booking/tables/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_all_bookings_unauthenticated(self):
        """Test that unauthenticated users cannot access bookings"""
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/booking/tables/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_single_booking(self):
        """Test retrieving a single booking"""
        response = self.client.get(f"/api/booking/tables/{self.booking.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Alice Johnson")

    def test_create_booking(self):
        """Test creating a new booking"""
        response = self.client.post(
            "/api/booking/tables/", self.booking_data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 2)
        self.assertEqual(response.data["name"], "Jane Smith")

    def test_update_booking(self):
        """Test updating a booking"""
        updated_data = {
            "name": "Alice Updated",
            "no_of_guests": 4,
            "booking_date": "2026-02-13",
        }
        response = self.client.put(
            f"/api/booking/tables/{self.booking.id}/", updated_data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.name, "Alice Updated")
        self.assertEqual(self.booking.no_of_guests, 4)

    def test_partial_update_booking(self):
        """Test partially updating a booking (PATCH)"""
        partial_data = {"no_of_guests": 3}
        response = self.client.patch(
            f"/api/booking/tables/{self.booking.id}/", partial_data, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.booking.refresh_from_db()
        self.assertEqual(self.booking.no_of_guests, 3)
        self.assertEqual(self.booking.name, "Alice Johnson")  # Other fields unchanged

    def test_delete_booking(self):
        """Test deleting a booking"""
        response = self.client.delete(f"/api/booking/tables/{self.booking.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Booking.objects.count(), 0)


class UserAuthenticationTest(TestCase):
    """Test cases for user authentication"""

    def setUp(self):
        self.client = APIClient()
        self.user_data = {
            "username": "newuser",
            "password": "newpass123",
            "email": "newuser@example.com",
        }

    def test_user_registration(self):
        """Test user registration via Djoser"""
        response = self.client.post("/auth/users/", self.user_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_user_login(self):
        """Test user login and token retrieval"""
        # First create a user
        user = User.objects.create_user(username="loginuser", password="loginpass123")

        # Then try to login
        login_data = {"username": "loginuser", "password": "loginpass123"}
        response = self.client.post("/auth/token/login/", login_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("auth_token", response.data)
