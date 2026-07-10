class Account:
    def __init__(self):
        self._UserId = None
        self._UserName = None
        self._UserEmail = None

    def getUserId(self):
        return self._UserId
    def setUserId(self, UserId):
        if isinstance(UserId, str) and len(UserId.strip()) > 0:
            self._UserId = UserId
        else:
            print("user id not fond")

    def getUserName(self):
        return self._UserName
    def setUserName(self, UserName):
        if isinstance(UserName, str) and len(UserName.strip()) > 0:
            self._UserName = UserName
        else:
            print("user name not found")

    def getUserEmail(self):
        return self._UserEmail
    def setUserEmail(self, UserEmail):
        if isinstance(UserEmail, str) and len(UserEmail.strip()) > 0:
            self._UserEmail = UserEmail
        else:
            print("user email not found")
            