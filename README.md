# 📊 Cryptocurrency Price Tracker

A simple and efficient **Python Web Scraping Project** that tracks real-time cryptocurrency prices, stores them in a CSV file, and visualizes price trends over time.

---

## 🚀 Features

- 🔍 Scrapes live cryptocurrency prices  
- 💾 Saves data automatically into `prices.csv`  
- 📈 Visualizes historical price trends  
- ⏱️ Allows periodic scraping (optional)  
- 🧰 Beginner-friendly and extendable  
- 🛠️ Can be upgraded into a dashboard or API  

---

## 🧱 Project Structure
```
crypto-price-tracker/
│
├── web.py # Main scraper script
├── analyze.py # Visualization script
├── data/
│ └── prices.csv # Auto-generated price data
└── README.md # Documentation
```

---

## 🛠️ Technologies Used

- Python 3  
- `requests` — Fetch webpage data  
- `beautifulsoup4` — HTML parsing  
- `pandas` — Data handling  
- `matplotlib` — Graph plotting  
- CSV file storage  

---

## 📥 Installation

### 1. Clone the repository

```sh
git clone https://github.com/yourusername/crypto-price-tracker.git
cd crypto-price-tracker
```
### 2. Install dependencies
```
pip install requests beautifulsoup4 pandas matplotlib

```
## ▶️ Usage
## Run the scraper
```
python web.py

```
The script will scrape the latest price and save it to:
```
data/prices.csv

```
---
### Plot the price history

```
python analyze.py

```
---
## 🧪 Sample Terminal Output

```
Enter coin symbol: BTC
[+] Saved BTC = $43251.22 at 2025-01-01 14:20:10

```
## 🔍 How It Works

1. Sends a request to the target cryptocurrency webpage  
2. Parses the HTML using **BeautifulSoup**  
3. Extracts and cleans the price value  
4. Saves the data with a timestamp into a **CSV file**  
5. The visualization script loads the CSV and displays a **price-time graph**

---

## 🔮 Future Enhancements

- Add support for **multi-coin tracking**  
- Use **SQLite / MySQL** instead of CSV  
- Build a **real-time Flask dashboard**  
- Add **email or Telegram bot notifications**  
- Integrate **official cryptocurrency APIs** for more accuracy  

---

## ⚠️ Legal Notice

This project is for **educational purposes only**.  
Always review a website’s **Terms of Service** and **robots.txt** before scraping.

---

## 🤝 Contributing

Pull requests are welcome!  
Fork the repository, make improvements, and submit a PR.

---

## 📧 Contact

**Benishan Geofray B S**  
📩 **Email:** geofray2005@gmail.com  
🌐 **Portfolio:** [thunder-2005.web.app](https://thunder-2005.web.app)


