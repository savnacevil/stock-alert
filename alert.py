import requests
import os
import smtplib

API_KEY = os.getenv("FINNHUB_KEY")
EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("EMAIL_PASSWORD")

stocks = ["AAPL", "TSLA", "NVDA"]

def send_email(message):
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL, PASSWORD)
        server.sendmail(EMAIL, EMAIL, message)

for symbol in stocks:
    url = f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={API_KEY}"
    data = requests.get(url).json()
    
    change_percent = ((data["c"] - data["pc"]) / data["pc"]) * 100

    if change_percent >= 10:
        send_email(
            f"Subject: Stock Alert 🚨\n\n{symbol} is up {change_percent:.2f}% today!"
        )
