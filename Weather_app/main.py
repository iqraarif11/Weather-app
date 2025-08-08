# main.py
from weather_fetcher import get_weather

def save_to_file(content, filename="weather_report.txt"):
    with open (filename, "w") as file:
        file.write(content)
    print(f"\n Weather report saved to {filename}")

def main():
    api_key = "a839c0f0967f1c83218d9c628a5de08d"#Replace this with your real open weather
    city = input("Enter city name:")
    report = get_weather(city, api_key) 

    print("\n Weather Report:")
    print(report)

    save_to_file(report)

if __name__=="__main__":
    main() 