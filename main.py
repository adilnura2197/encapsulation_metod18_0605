class Device:
    def __init__(self, power):
        self._power = power


class Phone(Device):
    def __init__(self, power, battery):
        super().__init__(power)
        self._battery = battery

    def turn_on(self):
        print("On")

    def call(self):
        print("Calling...")

    def charge(self, x):
        self._battery += x
        print(self._battery)


p1 = Phone(50, 30)

p1.turn_on()
p1.call()
p1.charge(20)
