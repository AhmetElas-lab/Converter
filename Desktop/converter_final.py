import customtkinter as ctk
import time

class ConverterLogic:
    def cel_to_fer(celsius):
        return (celsius * 1.8) + 32

    def fer_to_cel(fahrenheit):
        return (fahrenheit - 32) / 1.8

    def m_to_ft(meter):
        return meter * 3.2808

    def ft_to_m(feet):
        return feet / 3.2808

    def currency_convert(amount, rate):
        return amount * rate

    def time(hour,time_line):
        return hour + time_line


def clear_sub_buttons():
    buttonCToF.place_forget()
    buttonFTC.place_forget()
    buttonMTF.place_forget()
    buttonFTM.place_forget()
    buttonusd.place_forget()
    buttonTl.place_forget()

def tempeture_menu():
    clear_sub_buttons()
    buttonCToF.place(x=150, y=0)
    buttonFTC.place(x=300, y=0)

def megures_menu():
    clear_sub_buttons()
    buttonMTF.place(x=150, y=27)
    buttonFTM.place(x=300, y=27)

def rate_menu():
    clear_sub_buttons()
    buttonusd.place(x=150, y=53)
    buttonTl.place(x=300, y=53)

def calculate(conversion_type):
    try:
        val = float(entry_input.get())
        
        if conversion_type == "C_to_F":
            res = ConverterLogic.cel_to_fer(val)
            result_label.configure(text=f"Sonuç: {res:.2f} °F")
            
        elif conversion_type == "F_to_C":
            res = ConverterLogic.fer_to_cel(val)
            result_label.configure(text=f"Sonuç: {res:.2f} °C")
            
        elif conversion_type == "M_to_Ft":
            res = ConverterLogic.m_to_ft(val)
            result_label.configure(text=f"Sonuç: {res:.2f} feet")
            
        elif conversion_type == "Ft_to_M":
            res = ConverterLogic.ft_to_m(val)
            result_label.configure(text=f"Sonuç: {res:.2f} metre")
            
        elif conversion_type in ["USD_to_TL", "TL_to_USD"]:
            rate = float(entry_rate.get())
            res = ConverterLogic.currency_convert(val, rate)
            unit = "TL" if conversion_type == "USD_to_TL" else "USD"
            result_label.configure(text=f"Sonuç: {res:.2f} {unit}")
            
    except ValueError:
        result_label.configure(text="Hata: Geçersiz sayı girdiniz!")
        app.after(2000, lambda: result_label.configure(text=""))

app = ctk.CTk()
app.title("Converter App")
app.geometry("600x400")

label_info = ctk.CTkLabel(app, text="Değer Girin:")
label_info.place(x=20, y=120)

entry_input = ctk.CTkEntry(app, placeholder_text="Örn: 100")
entry_input.place(x=120, y=120)

label_rate_info = ctk.CTkLabel(app, text="Döviz Kuru (Sadece Para için):")
label_rate_info.place(x=20, y=160)

entry_rate = ctk.CTkEntry(app, placeholder_text="Örn: 32.5")
entry_rate.place(x=200, y=160)

result_label = ctk.CTkLabel(app, text="Sonuç: ", font=("Arial", 16, "bold"))
result_label.place(x=20, y=220)

buttonCToF = ctk.CTkButton(
    app, text="celcius -> fahr", fg_color="red", hover_color="gray", text_color="white", command=lambda: calculate("C_to_F"))

buttonFTC = ctk.CTkButton(
    app, text="fahr -> celcius", fg_color="red", hover_color="gray", text_color="white", command=lambda: calculate("F_to_C"))

buttonCel = ctk.CTkButton(app, text="temperature", fg_color="blue", hover_color="gray", text_color="white", command=tempeture_menu)
buttonCel.place(x=0, y=0)

buttonMTF = ctk.CTkButton(app, text="metre -> feet", fg_color="red", hover_color="gray", text_color="white", command=lambda: calculate("M_to_Ft"))

buttonFTM = ctk.CTkButton(app, text="feet -> metre", fg_color="red", hover_color="gray", text_color="white", command=lambda: calculate("Ft_to_M"))

buttonM = ctk.CTkButton(app, text="measures", fg_color="blue", hover_color="gray", text_color="white", command=megures_menu)
buttonM.place(x=0, y=27)

buttonusd = ctk.CTkButton(app, text="usd -> tl", fg_color="red", hover_color="gray", text_color="white", command=lambda: calculate("USD_to_TL"))

buttonTl = ctk.CTkButton(app, text="tl -> usd", fg_color="red", hover_color="gray", text_color="white", command=lambda: calculate("TL_to_USD"))

buttonMONEY = ctk.CTkButton(app, text="rate", fg_color="blue", hover_color="gray", text_color="white", command=rate_menu)
buttonMONEY.place(x=0, y=53)

app.mainloop()