# main.py

from Models.network import Network
from Repositories.UserRepository import UserRepository
from Controllers.UserController import UserController

def main():
    # إنشاء اتصال قاعدة البيانات
    db = Network("localhost", "root", "1234567", "usersdata")
    db.open()

    # إنشاء الريبو وتمرير الاتصال
    repo = UserRepository(db)

    # إنشاء الكونترولر وتمرير الريبو
    controller = UserController(repo)

    # تشغيل النظام عبر الكونسول
    controller.run()

    # إغلاق الاتصال بعد الانتهاء
    db.close()

if __name__ == "__main__":
    main()
