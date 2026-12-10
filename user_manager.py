class UserManager:

    def __init__(self, users=[]):

        self.users = users

    def add_user(self, user_id, name):

        user = {
            "id": user_id,
            "name": name
        }

        self.users.append(user)

    def get_users(self):

        return self.users

    def find_user(self, user_id):

        for user in self.users:

            if user["id"] == user_id:
                return user

        return None


if __name__ == "__main__":

    manager1 = UserManager()
    manager2 = UserManager()

    manager1.add_user(1, "John")
    manager2.add_user(2, "David")

    print("Manager 1:", manager1.get_users())
    print("Manager 2:", manager2.get_users())
