class TV:
    def __init__(self, channel):
        self.channel = channel

    def next_channel(self):
        print("Keyingi kanal")

    def prev_channel(self):
        print("Oldingi kanal")


class ShopItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"{self.name} - {self.price} so'm")

    def discount(self):
        print("Chegirma qo‘llandi")
