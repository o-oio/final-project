# قائمة المنتجات (اسم المنتج، السعر)
products = [
    ["منتج 1", 10],
    ["منتج 2", 20],
    ["منتج 3", 30],
    ["منتج 4", 40],
    ["منتج 5", 50]
]

print("اختر رقم المنتج:\n")

for i, p in enumerate(products, start=1):
    print(f"{i} - {p[0]}")

try:
    choice = int(input("\nاكتب الرقم: "))

    if 1 <= choice <= 5:
        name, price = products[choice - 1]
        total = price + (price * 0.15)
        print(f"\nسعر {name} شامل الضريبة: {total} ريال")
    else:
        print("\n⚠ رقم المنتج غير صحيح!")
except ValueError:
    print("\n⚠ الرجاء إدخال رقم فقط!")