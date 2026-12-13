class MyName:
    """Опис класу / Документація"""

    total_names = 0  # Class Variable

    def __init__(self, name=None) -> None:
        """Ініціалізація класу"""
        if name is None:
            name = self.anonymous_user().name

        if not isinstance(name, str) or not name.isalpha():
            raise ValueError("Ім'я може містити лише літери")

        self.name = name.capitalize()
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self) -> str:
        """Class property return: повертаємо ім'я"""
        return f"My name is {self.name}"

    @property
    def my_email(self) -> str:
        """Class property return: повертаємо емейл"""
        return self.create_email()

    @property
    def full_name(self) -> str:
        """Повертає результат у форматі: User #<id>: <name> (<email>)"""
        return f"User #{self.my_id}: {self.name} ({self.my_email})"

    def create_email(self, domain: str = "itcollege.edu.ua") -> str:
        """Instance method з можливістю модифікувати значення після @"""
        return f"{self.name.lower()}@{domain}"

    def name_length(self) -> int:
        """Рахує кількість букв імені за допомогою len()"""
        return len(self.name)

    def save_to_file(self, filename: str = "users.txt") -> None:
        """Додає рядок із записом у файл"""
        with open(filename, "a", encoding="utf-8") as file:
            file.write(f"{self.full_name} | Кількість букв: {self.name_length()}\n")

    @classmethod
    def anonymous_user(cls):
        """Class method"""
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Hello to everyone!") -> str:
        """Static method"""
        return f"You say: {message}"


print("Розпочинаємо створювати об'єкти...")

# Замініть "olexandr" на своє ім'я
names = ("Bohdan", "Marta", None, "olexandr")
all_names = {}

for item in names:
    try:
        key = item if item is not None else "None"
        all_names[key] = MyName(item)
    except ValueError as err:
        print(f"Помилка для {item!r}: {err}")

for key, me in all_names.items():
    print(">" * 20)
    print("This is object:", me)
    print("This is object attribute:", me.name)
    print("This is full_name property:", me.full_name)
    print("This is letters count:", me.name_length())
    print(f"This is {type(MyName.whoami)}: {me.whoami}")
    print(f"This is {type(me.create_email)}: {me.create_email('gmail.com')}")
    print(f"This is static {type(MyName.say_hello)}: {me.say_hello('Привіт з ООП!')}")
    print(f"This is class variable {type(MyName.total_names)}: {MyName.total_names}")
    print("<>" * 20)
    me.save_to_file("users.txt")

print(f"We are done. We created {MyName.total_names} objects!")