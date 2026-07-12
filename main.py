from store.shop import show_products, find_product, buy_product
from store.products import Milk, Bread, Egg, Candy
import time

productss = [
    Milk("молоко", 11, 5.9),
    Bread("хліб", 9, 10.9),
    Egg("лоток", 6, 12.9),
    Candy("конхвети", 53, 5.9)
]

purse = float(input("Гаманець: "))

while True:
    global_g = input(
        "\n1: Показати товари\n"
        "2: Купити товар\n"
        "3: Знайти товар\n"
        "4: Вихід\n\n"
    ).lower()

    if global_g in ("1", "показати товари"):
        show_products(productss)
        time.sleep(2)

    elif global_g in ("2", "купити товар"):
        name_product = input("Продукт: ").lower()

        product = find_product(name_product, productss)

        if product:
            answer = input("Да | Ні: ").lower()
            purse = buy_product(product, purse, answer)
            print(f"\nБаланс: {purse:.2f} грн")
        else:
            print("Товар не знайдено.")

        time.sleep(2)

    elif global_g in ("3", "знайти товар"):
        search_product = input("Пошук: ").lower()

        product = find_product(search_product, productss)

        if product:
            print(product)
        else:
            print("Товар не знайдено.")

        time.sleep(2)

    elif global_g in ("4", "вихід", "вийти"):
        print("До побачення!")
        break

    else:
        print("Невірний вибір!")