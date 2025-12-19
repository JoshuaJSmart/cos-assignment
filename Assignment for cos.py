import tkinter as tk


mainland = {
    "Nigeria": "Abuja",
    "Ghana": "Accra",
    "Kenya": "Nairobi",
    "South Africa": "Pretoria",
    "Egypt": "Cairo",
	"France" : "Paris",
	"China" : "Beijing",
	"India" : "New Delhi",
	"Brazil" : "Brasília",  
	"Russia" : "Moscow",
	"Canada" : "Ottawa", 
	"Japan" : "Tokyo",
	"Australia" : "Canberra",
    
}


root = tk.Tk()
root.title("Mainland Dictionary")
root.geometry("300x250")

title = tk.Label(root, text="Mainland Dictionary", font=("Arial", 16, "bold"))
title.pack(pady=10)

for country, capital in mainland.items():
    label = tk.Label(root, text=f"{country} : {capital}", font=("Arial", 13))
    label.pack(anchor="w", padx=20)

root.mainloop()