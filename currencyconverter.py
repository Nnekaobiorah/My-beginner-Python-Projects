amount_currency = input("Select the currency (USD/CAD/EUR): ").upper()
amount = float(input("Enter the amount: "))
new_currency = input("Select the converted currency (USD/CAD/EUR): ").upper()

def USD(amount, currency):
    CAD_rate = 1.10
    EUR_rate = 1.50
    if currency == "CAD":
        dollar = amount * CAD_rate
    else:
        dollar = amount * EUR_rate
    return round(dollar, 2)
def CAD(amount, currency):
    USD_rate = 1.50
    EUR_rate = 1.70
    if currency == "USD":
        cad_dollar = amount * USD_rate
    else:
        cad_dollar = amount * EUR_rate
    return round(cad_dollar, 2)
def EUR(amount, currency):
    CAD_rate = 0.80
    USD_rate = 0.90
    if currency == "CAD":
        euro = amount * CAD_rate
    else:
        euro = amount * USD_rate
    return round(euro, 2)


if (new_currency == "USD" or new_currency == "EUR") and amount_currency == "CAD":
    print(amount, amount_currency, "is equal to", USD(amount, amount_currency), new_currency, "and", EUR(amount, amount_currency),"EUR")
elif (new_currency == "CAD" or new_currency == "USD") and amount_currency == "EUR":
    print(amount, amount_currency, "is equal to", CAD(amount, amount_currency), new_currency,"and", USD(amount, amount_currency), "USD")
elif (new_currency == "EUR" or new_currency == "CAD") and amount_currency == "USD" :
    print(amount, amount_currency, "is equal to", EUR(amount, amount_currency), new_currency,"and", CAD(amount, amount_currency), "CAD")
