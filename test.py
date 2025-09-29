from faker import Faker
mike = Faker()

for _ in range(10):
    birthday = mike.date_of_birth()
    credit_card = mike.credit_card_number()
    name = mike.name()
    print(f"{birthday} - {credit_card} - {name}")