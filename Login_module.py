# فایل لاگین افراد
from Files_module import files
from colorama import Fore, Style, init
import datetime

init()

class logins:

    def __init__(self, max_talash=3, log_file="login_logs.txt"):
        self.Files_module = files()
        self.max_talash = max_talash
        self.log_file = log_file

    def log(self, username, password):
        data = self.Files_module.read_as_file(self.Files_module.Persons_file)
        persons = data.get("Students", []) + data.get("Professors", [])
        for x in range(1, self.max_talash+1):
            if x > 1:
                username = input(Fore.GREEN + "Enter username again: " + Style.RESET_ALL).strip()
                password = input(Fore.GREEN + "Enter password again: " + Style.RESET_ALL).strip()
            us = next((u for u in persons if u["user_name"] == username), None)
            if us and us["password"] == password:
                self.log_event(username, True, user_type="Student" if us in data["Students"] else "Professor")
                print(f"Login successful! Welcome {us['first_name']} {us['last_name']} ({'Student' if us in data['Students'] else 'Professor'})")
                return True
            else:
                print(f"talash {x}/{self.max_talash} na mvafagh bod!")
        return False

    def log_event(self, username, success, user_type=None):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "SUCCESS" if success else "FAILURE"
        info = f"{user_type}" if user_type else ""
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(f"[{timestamp}] {status} - Username: {username}{info}\n")

    def Change_password(self, username, old_pas, new_pas):
        if len(new_pas) < 8:
            print("New password must be at least 8 characters!")
            return False
        data = self.Files_module.read_as_file(self.Files_module.Persons_file)
        find_person = next((f for f in data.get(
            "Students", []) + data.get("Professors", []) if f['user_name'] == username), None)
        if not find_person:
            print("user name yaft nashod!")
            return False

        if find_person['password'] != old_pas:
            print("The password is wrong!")
            return False

        find_person['password'] = new_pas

        def updat_pas_in_file(u):
            for list_names in ["Students", "Professors"]:
                for user in u[list_names]:
                    if user["user_name"] == username:
                        user['password'] = new_pas
            return u
        status = self.Files_module.updat_files(
            self.Files_module.Persons_file, updat_pas_in_file)

        if status:
            print("Password changed successfully!")
            self.log_event(username, True, user_type="Student" if find_person in data.get(
                "Students", []) else "Professor")
            return True
        else:
            print("Error at Change password!")
            self.log_event(username, False)
            return False


if __name__ == "__main__":
    print("This file is run as the main program")
