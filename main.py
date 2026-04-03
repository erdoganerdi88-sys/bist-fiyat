from flask import Flask, jsonify
from flask_cors import CORS
import yfinance as yf

app = Flask(__name__)
CORS(app)  # Tüm domainlerden erişime izin ver

@app.route('/fiyat/<ticker>')
def fiyat(ticker):
    try:
        symbol = ticker.upper() + '.IS'
        data = yf.Ticker(symbol)
        fiyat = data.fast_info['last_price']
        return jsonify({ 'ticker': ticker.upper(), 'fiyat': round(fiyat, 2) })
    except Exception as e:
        return jsonify({ 'ticker': ticker.upper(), 'fiyat': None, 'hata': str(e) }), 200

@app.route('/fiyatlar/<tickers>')
def fiyatlar(tickers):
    liste = [t.strip().upper() for t in tickers.split(',') if t.strip()]
    sonuc = {}
    for ticker in liste:
        try:
            symbol = ticker + '.IS'
            data = yf.Ticker(symbol)
            sonuc[ticker] = round(data.fast_info['last_price'], 2)
        except:
            sonuc[ticker] = None
    return jsonify(sonuc)

@app.route('/')
def index():
    return jsonify({ 'durum': 'çalışıyor', 'kullanim': '/fiyat/TUPRS veya /fiyatlar/TUPRS,FROTO,AKBNK' })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
