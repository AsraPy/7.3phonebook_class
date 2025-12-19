class PhoneBook:
    def __init__(self,file_path):
        self.file_path = file_path
    def add_contact(self):
        name = input("نام مخاطب را وارد کنيد:")
        phone =input("شماره تلفن را وارد کنيد:")

        with open(self.file_path,"a",encoding="utf-8")as file:
            file.write(f"{name},{phone}\n")
        print("مخاطب با موفقيت ذخيره شد.")

    def show_contacts(self):
        try:
            with open(self.file_path,"r",encoding="utf-8")as file:
                lines = file.readlines()
                if not lines:
                    print("دفترچه تلفن خالي است.")
                    return
                            
                print("\nليست مخاطبين:")
                for line in lines:
                    name,phone = line.strip().split(",")
                    print(f"نام:{name},شماره:{phone}")
        except FileNotFoundError:
            print("فايل دفترچه تلفن وجود ندارد")


    def search_contact(self):
        search_name = input("نام مخاطب مورد نظر را وارد کنيد:")
        found = False
        try:
            with open(self.file_path,encoding="utf-8")as file:
                for line in file:
                    name,phone = line.strip().split(",")
                    if name.lower() == search_name.lower():
                        print(f"مخاطب پيدا شد.نام{name},شماره{phone}")
                        found = True
                        break
            if not found:
                print("مخاطب پيدا نشد.")
        except FileNotFoundError:
            print("فايل دفترچه تلفن وجود ندارد.")

    def menu(self):
        while True:
            print("\nمنوي دفترچه تلفن")
            print("1.افزودن مخاطب")
            print("2.نمايش همه مخاطبين")
            print("3.جستجوي مخاطب")
            print("4.خروج")

            choice = input("يک گزينه را انتخاب کنيد.")
            if choice == "1":
                self.add_contact()
            elif choice == "2":
                self.show_contacts()
            elif choice == "3":
                self.search_contact()
            elif choice == "4":
                print("برنامه بسته شد.")
                break
            else:
                print("گزينه نامعتبر است.")
phonebook = PhoneBook("phonebook.txt")
phonebook.menu()
