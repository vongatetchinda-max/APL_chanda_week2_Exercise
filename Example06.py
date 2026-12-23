sub_total = float(input("Enter the amount ($):"))

if sub_total >= 20:
    delivery =0
elif sub_total >= 10:
    delivery = 1
else:
    delivery = 2

total = sub_total + delivery

print("Order amount: ", sub_total, "USD")
print("Delivery fee:", delivery, "USD")
print("Total amount:", total, "USD")