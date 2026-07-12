import time

def show_products(products):
    for product in products:
        print(f"{product}\n")
        time.sleep(0.5)


def find_product(sreach_product, products=str):
    print(f"Пошук Продукта: {sreach_product}\n")
    time.sleep(3)
    for p in products:
        if p.name == sreach_product:
            return p
        else:
            return f"--продукт {sreach_product} не знайдено"
    return None


def buy_product(buy_product, purse, answer):
    print(f"Ви хочете купити {buy_product}?")
    if answer not in ("да", "ні"):
        print(f"--\"{answer}\" невірно введені дані--")
    
    if buy_product.cilcist > 0 and answer == "да" and purse >= buy_product.price:
        print("--Йде оплата--")
        time.sleep(5)
        print(f"--{buy_product} оплачено--")
        buy_product.cilcist -= 1
        purse -= buy_product.price
    elif buy_product.cilcist <= 0 and answer == "да" and purse >= buy_product.price:
        time.sleep(3)
        print(f"--Кількість {buy_product}: 0--")
    elif buy_product.cilcist >= 0 and answer == "ні" and purse >= buy_product.price:
        time.sleep(2)
        print("--Повернення на головну--")
    elif buy_product.cilcist >= 0 and answer == "да" and purse < buy_product.price:
        time.sleep(3)
        print(f"--Недостатньо на рахунку--")
    
    return purse