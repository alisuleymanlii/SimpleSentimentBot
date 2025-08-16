# Simple Sentiment Bot 🤖

This is a simple **sentiment analysis bot** written in Python using the **TextBlob** library.  
It analyzes the input text and classifies it as **Positive**, **Negative**, or **Neutral**, showing the sentiment score as a percentage.  

---

## 🚀 Features
- Detects whether text is **positive**, **negative**, or **neutral**  
- Shows sentiment score in **percentage**  
- Simple **command-line interface**  
- Exit option with the keyword `"cix"`  

---

## 🛠️ Requirements
- Python 3.8+  
- [TextBlob](https://textblob.readthedocs.io/en/dev/)  

Install dependencies with:
```bash
pip install textblob
````

---

## ▶️ Usage

Run the script:

```bash
python sentiment_bot.py
```

Example interaction:

```
Sadə sentiment botuna xos geldiniz
Cix yazaraq süni intellektdən çıxa bilərsiz.

Mətn daxil edin: Mən çox xoşbəxtəm!
Müsbet | 60.0

Mətn daxil edin: Hava çox pisdi.
Menfi | -50.0

Mətn daxil edin: Bu sadəcə bir cümlədir.
Neytral | 0.0

Mətn daxil edin: cix
Dayandirildi
```

---

## 👨‍💻 Author

**Ali Suleymanli**

---

✨ Enjoy experimenting with **sentiment analysis**!

