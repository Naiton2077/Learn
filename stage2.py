def countdown(n: int):
    while n > 0:
        yield n
        n -= 1

class ShoppingCart:
    def __init__(self):
        self.items = []

    def __getitem__(self, index: int):
        if type(index) != int:
            raise TypeError('Число пиши ебень')
        return self.items[index]

    def __len__(self):
        return len(self.items)


if __name__ == "__main__":
    cart = ShoppingCart()
    cart.items.append('Phone')
    cart.items.append('Zalypa')
    print(len(cart))
    print(cart[0])