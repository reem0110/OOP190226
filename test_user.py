import unittest
from datetime import date
from user import User
from user_service import UserService
from user_util import UserUtil

class TestUser(unittest.TestCase):
    def test_age(self):
        u = User(1, "John", "Doe", date(2000, 1, 1))
        self.assertTrue(u.get_age() > 0)

class TestUserService(unittest.TestCase):
    def test_add_find(self):
        u = User(2, "Anna", "Smith", date(1999, 5, 5))
        UserService.add_user(u)
        self.assertEqual(UserService.find_user(2), u)

    def test_delete(self):
        UserService.delete_user(2)
        self.assertIsNone(UserService.find_user(2))

class TestUserUtil(unittest.TestCase):
    def test_password(self):
        p = UserUtil.generate_password()
        self.assertTrue(UserUtil.is_strong_password(p))

    def test_email(self):
        e = UserUtil.generate_email("John", "Doe", "gmail.com")
        self.assertTrue(UserUtil.validate_email(e))

if __name__ == "__main__":
    unittest.main()
