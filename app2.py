from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def index():
    url = 'https://www.cbr-xml-daily.ru/daily_json.js'
    response = requests.get(url)
    data = response.json()
    
    usd = data['Valute']['USD']['Value']
    eur = data['Valute']['EUR']['Value']
    
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Курс валют</title>
        <style>
            body {{ font-family: Arial; text-align: center; padding: 50px; }}
            h1 {{ color: #333; }}
            p {{ font-size: 28px; }}
        </style>
    </head>
    <body>
        <h1>💰 Курс валют на сегодня</h1>
        <p>🇺🇸 Доллар США: {usd} ₽</p>
        <p>🇪🇺 Евро: {eur} ₽</p>
        <p><small>Данные от ЦБ РФ</small></p>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True, port=5001)
