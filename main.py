from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
        pass

class Phone(Field):
    def valid_phone_num(self):
        if len(self.value) < 10:
            # Поки що повертає лише рядок, щоб не було помилки через поверненя None
            return "Номер повинен буде більше 10 цифр"
        else:
            return self.value

class Record:
    def __init__(self, name, phones=None):
        self.name = Name(name)
        self.phones = phones if phones is not None else []

    def add_phone(self, phone):
        phone = Phone(phone)
        valid_phone = Phone.valid_phone_num(phone)
        self.phones.append(valid_phone)

    def remove_phone(self, phone):
        if phone in self.phones:
            self.phones.remove(phone)
        else:
            print("Номера не існує")
            
    
    def edit_phone(self, old_phone, new_phone):
        if old_phone in self.phones:
            index = self.phones.index(old_phone)
            self.phones[index] = new_phone
        else:
            print("Номера не існує") 

    def find_phone(self, phone):
        if phone in self.phones:
            return phone
        else:
            print("Номера не існує") 


    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, contact):
        self.data[contact.name.value] = contact.phones

    def find(self, name):
            # Якщо ключа немає, то буде None
            if self.data.get(name):
                return Record(name, self.data[name])
            else:
                print("Контакта не існує")
        
    def delete(self, name):
            self.data.pop(name)
        
# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# # Додавання запису John до адресної книги
book.add_record(john_record)

# # Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# # Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

# # Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# # Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

# # Видалення запису Jane
book.delete("Jane")
print(book)
