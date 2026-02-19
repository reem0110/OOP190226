from datetime import date
from user import User
from user_service import UserService
from user_util import UserUtil

uid = UserUtil.generate_user_id()
email = UserUtil.generate_email("John", "Doe", "gmail.com")
password = UserUtil.generate_password()

user = User(uid, "John", "Doe", date(2002, 3, 15), email, password)

UserService.add_user(user)

print(user.get_details())
print("Age:", user.get_age())
print("Total users:", UserService.get_number())
