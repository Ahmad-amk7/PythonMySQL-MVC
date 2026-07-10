# models/user_repository.py

from mysql.connector import Error
from Models.UserAccount import Account
from Models.network import Network

class UserRepository:
    def __init__(self, network):
        self._network = network

    def insert(self, account: Account):
        conn = self._network.get_connection()
        if conn is None:
            print("❌ لا يوجد اتصال بقاعدة البيانات")
            return

        try:
            cursor = conn.cursor()
            sql = "INSERT INTO users (user_id, user_name, user_email) VALUES (%s, %s, %s)"
            values = (account.getUserId(), account.getUserName(), account.getUserEmail())
            cursor.execute(sql, values)
            conn.commit()
            print("✅ تم إضافة المستخدم بنجاح")
        except Error as e:
            print(f"❌ خطأ أثناء الإضافة: {e}")

    def update(self, account: Account):
        conn = self._network.get_connection()
        if conn is None:
            print("❌ لا يوجد اتصال بقاعدة البيانات")
            return

        try:
            cursor = conn.cursor()
            sql = "UPDATE users SET user_name=%s, user_email=%s WHERE user_id=%s"
            values = (account.getUserName(), account.getUserEmail(), account.getUserId())
            cursor.execute(sql, values)
            conn.commit()
            print("🔄 تم تحديث بيانات المستخدم")
        except Error as e:
            print(f"❌ خطأ أثناء التحديث: {e}")

    def delete(self, userId):
        conn = self._network.get_connection()
        if conn is None:
            print("❌ لا يوجد اتصال بقاعدة البيانات")
            return

        try:
            cursor = conn.cursor()
            sql = "DELETE FROM users WHERE user_id=%s"
            cursor.execute(sql, (user_id,))
            conn.commit()
            print("🗑️ تم حذف المستخدم")
        except Error as e:
            print(f"❌ خطأ أثناء الحذف: {e}")

    def get_all(self):
        conn = self._network.get_connection()
        if conn is None:
            print("❌ لا يوجد اتصال بقاعدة البيانات")
            return []

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT user_id, user_name, user_email FROM users")
            rows = cursor.fetchall()

            accounts = []
            for row in rows:
                acc = Account()
                acc.setUserId(row[0])
                acc.setUserName(row[1])
                acc.setUserEmail(row[2])
                accounts.append(acc)

            return accounts
        except Error as e:
            print(f"❌ خطأ أثناء الجلب: {e}")
            return []

    def get_by_id(self, userId):
        conn = self._network.get_connection()
        if conn is None:
            print("❌ لا يوجد اتصال بقاعدة البيانات")
            return None

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT user_id, user_name, user_email FROM users WHERE userId=%s", (userId,))
            row = cursor.fetchone()

            if row:
                acc = Account()
                acc.setUserId(row[0])
                acc.setUserName(row[1])
                acc.setUserEmail(row[2])
                return acc
            else:
                print("⚠️ المستخدم غير موجود")
                return None

        except Error as e:
            print(f"❌ خطأ أثناء الجلب: {e}")
            return None
