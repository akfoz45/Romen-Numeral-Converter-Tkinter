def get_value(romen_int):
        if romen_int == "I":
            return 1
        elif romen_int == "V":
            return 5
        elif romen_int == "X":
            return 10
        elif romen_int == "L":
            return 50
        elif romen_int == "C":
            return 100
        elif romen_int == "D":
            return 500
        elif romen_int == "M":
            return 1000
        else:
            return 0


print("Welcome to Roman Numeral Converter.")
romen_int = ()
romen_int = input("Please enter a integer: ").upper()

arabic_int = 0
i = 0

while (i < len(romen_int)):

    current_val = get_value(romen_int[i])

    if (i+1) < len(romen_int):
        next_val = get_value(romen_int[i+1])
    
        if next_val > current_val:
            arabic_int = arabic_int + (next_val - current_val)
            i = i+2
        else:
            arabic_int = arabic_int + current_val
            i = i+1
    else:
        arabic_int = arabic_int + current_val        
        i = i+1



print(f"Arabic integer: {arabic_int}")

