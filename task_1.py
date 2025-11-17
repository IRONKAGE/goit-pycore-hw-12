import pickle

class AddressBook:
    def __init__(self):
        self.records = {}

    def add_record(self, name, phone):
        self.records[name] = phone

    def remove_record(self, name):
        if name in self.records:
            del self.records[name]

    def show_all(self):
        if not self.records:
            print("Адресна книга порожня.")
        else:
            for name, phone in self.records.items():
                print(f"{name}: {phone}")

def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)
    print(f"Дані збережено у файл: {filename}")

def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        print("Файл не знайдено, створюється нова адресна книга.")
        return AddressBook()
    except Exception as e:
        print(f"Помилка при завантаженні: {e}")
        return AddressBook()

def main():
    book = load_data()

    while True:
        command = input("\nВведіть команду (add/show/exit): ").strip().lower()

        if command == "add":
            name = input("Ім'я: ")
            phone = input("Телефон: ")
            book.add_record(name, phone)
        elif command == "show":
            book.show_all()
        elif command == "exit":
            save_data(book)
            print("👋 Вихід із програми. Дані збережено.")
            break
        else:
            print("Невідома команда.")

if __name__ == "__main__":
    main()
