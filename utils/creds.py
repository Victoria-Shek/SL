from decouple import config

class Creds:
    def __init__(self):
        self.host = config('dbhost')
        self.port = config('dbport')
        self.dbname = config('dbname')
        self.user = config('dbuser')
        self.password = config('dbpassword')