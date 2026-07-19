class Queue():
    def __init__(self, limit):
        self.limit = limit
        self.queueList = [None] * limit

        self.head = -1
        self.tail = -1