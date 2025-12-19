

class User:
    def __init__(self, first_name, last_name, username, email, phone=None, bio=None):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.phone = phone
        self.bio = bio


    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_info(self):
        return (
            f"Ism {self.first_name}"
            f"Familiya {self.last_name}"
            f"Username {self.username}"
            f"Email {self.email}"
            f"Telefon {self.phone}"
            f"Bio {self.bio}"
        )

    def update_email(self, new_email):
        self.email = new_email


    def update_phone(self, new_phone):
        self.phone = new_phone



user1 = User(
    first_name="Azamjon ",
    last_name="Sagdullayev ",
    username="azam_dev ",
    email="azamjonsagdullayev@gmail.com ",
    phone="+998901112233 ",
    bio="Pythondasturchi "
)

user2 = User(
    first_name="Dilshod",
    last_name="Karimov",
    username="dilshod_kr",
    email="dilshod@mail.com"
)


print(user1.get_info())
print(user2.get_info())


user1.update_email("azamjon@gmail.com")
user2.update_phone("+998991234567")


print(user1.get_info())
print(user2.get_info())








