class NotificationSystem:
    def __init__(self):
        self.users = {}
        self.notifications = []

    def add_user(self, user_id, name, email):
        self.users[user_id] = {'name': name, 'email': email}

    def remove_user(self, user_id):
        if user_id in self.users:
            del self.users[user_id]

    def send_notification(self, user_id, message):
        if user_id in self.users:
            self.notifications.append({'user_id': user_id, 'message': message})
            print(f"Notification sent to {self.users[user_id]['name']}")

    def get_notifications(self, user_id):
        return [n for n in self.notifications if n['user_id'] == user_id]

    def clear_notifications(self, user_id):
        self.notifications = [n for n in self.notifications if n['user_id'] != user_id]

class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

class Notification:
    def __init__(self, user_id, message):
        self.user_id = user_id
        self.message = message

def main():
    system = NotificationSystem()
    system.add_user(1, 'John Doe', 'john@example.com')
    system.add_user(2, 'Jane Doe', 'jane@example.com')
    system.send_notification(1, 'Hello, John!')
    system.send_notification(2, 'Hello, Jane!')
    system.send_notification(1, 'This is another notification')
    print(system.get_notifications(1))
    system.clear_notifications(1)
    print(system.get_notifications(1))

if __name__ == '__main__':
    main()