class Jar:
    def __init__(self, capacity=12):
        if capacity > 0:
            self._capacity = capacity
        else:
            raise ValueError
        self.cookie = 0

    def __str__(self):
        return f'{"🍪"*self.cookie}'

    def deposit(self, n):
        if n+self.cookie <= self.capacity:
            self.cookie += n
        else:
            raise ValueError

    def withdraw(self, n):
        if n+self.cookie >= self.capacity:
            self.cookie -= n
        else:
            raise ValueError

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self.cookie