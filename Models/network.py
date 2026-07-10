# models/network.py

import mysql.connector
from mysql.connector import Error

class Network:
    def __init__(self, host, user, password, database):
        self._host = host
        self._user = user
        self._password = password
        self._database = database
        self._connection = None

    def open(self):
        """فتح الاتصال مع قاعدة البيانات"""
        try:
            self._connection = mysql.connector.connect(
                host=self._host,
                user=self._user,
                password=self._password,
                database=self._database
            )
            print("✅ تم فتح الاتصال بقاعدة البيانات")
        except Error as e:
            print(f"❌ خطأ في الاتصال بقاعدة البيانات: {e}")
            self._connection = None

    def close(self):
        """إغلاق الاتصال مع قاعدة البيانات"""
        if self._connection is not None and self._connection.is_connected():
            self._connection.close()
            print("🔒 تم إغلاق الاتصال بقاعدة البيانات")
            self._connection = None

    def get_connection(self):
        """إرجاع كائن الاتصال لاستخدامه في الاستعلامات"""
        return self._connection
