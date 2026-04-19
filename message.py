import datetime
class Message:
    def __init__(self,text,author:str) -> None:
        self.text=text
        self.author=author
        self.date=datetime.datetime.now()