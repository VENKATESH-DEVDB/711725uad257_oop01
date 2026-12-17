class Counter:
    def __init__(self, count=0):
        self.count = count

    def increment(self):
        self.count += 1


c = Counter()
c.increment()
c.increment()
print(c.count)