import tkinter as tk
from tkinter import messagebox
from weather_fetcher import get_weather

def fetch_weather():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return
    
    try:
        api_key ="a839c0f0967f1c83218d9c628a5de08d"#Replace with your own api key
        report = get_weather(city, api_key)

        result_text.delete(1.0, tk.END)
        result_text.insert(tk.END, report)
        
        #save to a file
        with open("weather_report.txt", "w") as file:
            file.write(report)
        status_label.config(text="✅ Weather report saved to weather_report.txt")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch weather data.\n{str(e)}")

        #GUI SETUP
root = tk.Tk()
root.title("Weather App by Iqra Arif")
root.geometry("500x400")
root.config(bg="#5F5D5D") 

title_label = tk.Label(root, text="Weather Report Generator", font=("Arial", 18, "bold"), bg="#5F5D5D")
title_label.pack(pady=10)

city_label = tk.Label(root, text="Enter City Name:", font=("arial",13), bg="#5F5D5D")
city_label.pack()

city_entry = tk.Entry(root, font=("Arial", 13),width=30)
city_entry.pack(pady=5)

fetch_button = tk.Button(root, text="Get Weather", font=("Arial",12), command= fetch_weather,bg="#F8976A",fg="white")
fetch_button.pack(pady=10)

result_text = tk.Text(root, height=12, width=55, font=("Courier New",10))
result_text.pack(pady=10)
status_label = tk.Label(root, text="",font=("Arial",10),fg="black", bg="#5F5D5D")
status_label.pack()

root.mainloop()