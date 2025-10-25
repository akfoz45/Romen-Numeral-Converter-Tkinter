import tkinter as tk
import re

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

def convert_and_display():
    roman_str = entry_roman.get().upper()     
    if not roman_str:
        label_error.config(text="Lütfen bir değer girin.")
        label_result_info.congig(text="-")
        return
    
    if not re.fullmatch(r'^[IVXLCDM]+$', roman_str):
        label_error.config(text="Geçersiz karakter girdiniz.\n(Sadec I, V, X, L, C, D, M)")
        label_result_info.config(text="-")
        return
    
    roman_numeral_pattern = r'^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$'
    
    if not re.fullmatch(roman_numeral_pattern, roman_str):
        label_error.config(text="Geçersiz Romen rakamı formatı.\n(Örn: 'IIII' veya 'VV' kabul edilmez)")
        label_result_info.config(text="-")
        return

    label_error.config(text="-")

    arabic_int = 0
    i = 0

    while (i < len(roman_str)):
        current_val = get_value(roman_str[i])

        if (i+1) < len(roman_str):
            next_val = get_value(roman_str[i+1])
        
            if next_val > current_val:
                arabic_int = arabic_int + (next_val - current_val)
                i = i+2
            else:
                arabic_int = arabic_int + current_val
                i = i+1
        else:
            arabic_int = arabic_int + current_val     
            i = i+1
        
    label_result_info.config(text=f"{arabic_int}")


window = tk.Tk()
window.title("Romen Rakamı Dönüştürücü")
window.geometry("350x300")
window.resizable(False, False)

main_frame = tk.Frame(window, padx=20, pady=20)
main_frame.pack(fill="both", expand=True)

label_info = tk.Label(main_frame, text="Romen Rakamı Girin:", font=("Helvetica", 12))
label_info.pack(pady=5)

entry_roman = tk.Entry(main_frame, font=("Helvetica", 14), width=25, justify="center")
entry_roman.pack(padx=5, ipady=4)

label_error = tk.Label(main_frame, text="", font=("Helvetica", 10), fg="red")
label_error.pack(pady=2)

button_convert = tk.Button(
    main_frame,
    text="Dönüştür",
    font=("Helvetica", 12, "bold"),
    command=convert_and_display,
    bg="#007BFF",
    fg="white",
    padx=10,
    pady=5
)
button_convert.pack(pady=10)

label_result_info = tk.Label(main_frame, text="Arap Rakamı Karşılığı:", font=("Helvetica", 12))
label_result_info.pack()

window.bind('<Return>', lambda event: convert_and_display())

window.mainloop()