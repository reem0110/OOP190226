from datetime import datetime, date

class User:
    def __init__(self, user_id, name, surname, birthday, email=None, password=None):
        self.user_id = user_id
        self.name = name
        self.surname = surname
        self.birthday = birthday  # datetime/date object
        self.email = email
        self.password = password

    def get_details(self):
        return f"ID: {self.user_id}, Name: {self.name} {self.surname}, Email: {self.email}"

    def get_age(self):
        today = date.today()
        return today.year - self.birthday.year - (
            (today.month, today.day) < (self.birthday.month, self.birthday.day)
        )
