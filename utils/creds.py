from decouple import config

class Creds:
    def __init__(self):
        self.host = config("DB_HOST")
        self.port = config("DB_PORT")
        self.dbname = config("DB_NAME")
        self.user = config("DB_USER")
        self.password = config("DB_PASSWORD")