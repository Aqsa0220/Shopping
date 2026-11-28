name = input("Enter customer name: ")
product = input("Enter product name: ")
days_since_purchase = int(input("Enter number of days since purchase: "))

print("Customer:",name)
print("Product:",product)

if days_since_purchase <= 7:
    print("Return Eligible.")
else:
    print("Return not Eligible.")