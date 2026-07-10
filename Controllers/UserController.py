# controllers/user_controller.py

from Models.UserAccount import Account

class UserController:
    def __init__(self, userRepository):
        self._repo = userRepository

    def menu(self):
        print("\n===== User Controller =====")
        print("1. Add new user")
        print("2. Update user")
        print("3. Delete user")
        print("4. Show all users")
        print("5. Find user by ID")
        print("6. Exit")

    def run(self):
        while True:
            self.menu()
            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.add_user()

            elif choice == "2":
                self.update_user()

            elif choice == "3":
                self.delete_user()

            elif choice == "4":
                self.get_all_users()

            elif choice == "5":
                self.get_user_by_id()

            elif choice == "6":
                print("Exiting the system...")
                break

            else:
                print("Invalid option, please try again.")

    def add_user(self):
        print("\n--- Add New User ---")
        acc = Account()

        userId = input("Enter user ID: ").strip()
        userName = input("Enter user name: ").strip()
        userEmail = input("Enter user email: ").strip()

        acc.setUserId(userId)
        acc.setUserName(userName)
        acc.setUserEmail(userEmail)

        self._repo.insert(acc)

    def update_user(self):
        print("\n--- Update User ---")
        userId = input("Enter user ID: ").strip()

        acc = Account()
        acc.setUserId(userId)

        userName = input("Enter new name: ").strip()
        userEmail = input("Enter new email: ").strip()

        acc.setUserName(userName)
        acc.setUserEmail(userEmail)

        self._repo.update(acc)

    def delete_user(self):
        print("\n--- Delete User ---")
        userId = input("Enter user ID: ").strip()
        self._repo.delete(userId)

    def get_all_users(self):
        print("\n--- All Users ---")
        users = self._repo.get_all()

        if len(users) == 0:
            print("No users found.")
            return

        for u in users:
            print(f"ID: {u.getUserId()} | Name: {u.getUserName()} | Email: {u.getUserEmail()}")

    def get_user_by_id(self):
        print("\n--- Find User ---")
        userId = input("Enter user ID: ").strip()

        user = self._repo.get_by_id(userId)
        if user:
            print(f"ID: {user.getUserId()} | Name: {user.getUserName()} | Email: {user.getUserEmail()}")
        else:
            print("User not found.")
