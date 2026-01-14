from flask import Flask, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 1. Veritabanı Yapılandırması
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///asallar.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 2. Veritabanı Tablosu
class Sorgu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sayi = db.Column(db.Integer)
    sonuc = db.Column(db.String(20))

with app.app_context():
    db.create_all()

# 3. Algoritmalar
def asal_kontrol(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def sonraki_asali_bul(n):
    aday = n + 1
    while True:
        if asal_kontrol(aday):
            return aday
        aday += 1

# 4. API Yolları (Her isimden sadece BİR tane olmalı!)
@app.route('/')
def ana_sayfa():
    return render_template('index.html')

@app.route('/kontrol/<int:sayi>')
def api_kontrol(sayi):
    durum = asal_kontrol(sayi)
    sonraki = sonraki_asali_bul(sayi)
    sonuc_metni = "Asal" if durum else "Asal Değil"
    
    yeni_kayit = Sorgu(sayi=sayi, sonuc=sonuc_metni)
    db.session.add(yeni_kayit)
    db.session.commit()
    
    return jsonify({
        "sayi": sayi,
        "asal_mi": durum,
        "sonraki_asal": sonraki,
        "mesaj": f"{sayi} sayısı {sonuc_metni}. Bir sonraki asal: {sonraki}"
    })

@app.route('/istatistik')
def istatistik():
    toplam = Sorgu.query.count()
    asal_olanlar = Sorgu.query.filter_by(sonuc='Asal').count()
    oran = round((asal_olanlar / toplam * 100), 2) if toplam > 0 else 0
    return jsonify({"toplam_sorgu": toplam, "asal_orani": oran})

@app.route('/son-aramalar')
def son_aramalar():
    # Bu fonksiyon kodda sadece burada tanımlı olmalı!
    sorgular = Sorgu.query.order_by(Sorgu.id.desc()).all()
    return jsonify([{"sayi": s.sayi, "sonuc": s.sonuc} for s in sorgular])

if __name__ == '__main__':
    app.run(debug=True)