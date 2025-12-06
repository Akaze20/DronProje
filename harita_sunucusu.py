from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/veri_cek')
def veri_cek():
    # JSON dosyasını okuyup haritaya gönderir
    if os.path.exists('veri.json'):
        with open('veri.json', 'r') as f:
            try:
                data = json.load(f)
                return jsonify(data)
            except:
                return jsonify([])
    return jsonify([])

if __name__ == '__main__':
    # Localhost 5000 portunda çalışır
    print("🌍 Harita Sunucusu Başlatıldı: http://127.0.0.1:5000")
    app.run(debug=True, use_reloader=True)