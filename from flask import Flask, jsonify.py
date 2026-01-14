from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 1. Veritabanı Yapılandırması (SQLite - Dosya tabanlı veritabanı)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///asallar.db'
db = SQLAlchemy(app)

# 2. Veritabanı Tablosu (Model)
class Sorgu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sayi = db.Column(db.Integer)
    sonuc = db.Column(db.String(20))

# Veritabanını oluştur
with app.app_context():
    db.create_all()

# 3. Asal Sayı Kontrol Fonksiyonu
def asal_kontrol(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

# 4. API Endpoint (Dışarıya açılan kapı)
@app.route('/kontrol/<int:sayi>', methods=['GET'])
def api_kontrol(sayi):
    durum = asal_kontrol(sayi)
    sonuc_metni = "Asal" if durum else "Asal Değil"
    
    # Veritabanına Kaydet
    yeni_kayit = Sorgu(sayi=sayi, sonuc=sonuc_metni)
    db.session.add(yeni_kayit)
    db.session.commit()
    
    return jsonify({
        "sayi": sayi,
        "asal_mi": durum,
        "mesaj": f"{sayi} sayısı {sonuc_metni}."
    })

if __name__ == '__main__':
    app.run(debug=True)