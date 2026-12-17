from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    @property
    def seconds(self):
        return {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }[self]

    def next(self):
        order = [Light.RED, Light.GREEN, Light.AMBER]
        return order[(order.index(self) + 1) % len(order)]


light = Light.RED
for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()
