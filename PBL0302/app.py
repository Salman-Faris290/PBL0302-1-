from peewee import *
from flask import Flask, render_template, request, url_for, redirect, flash

app = Flask(__name__)
app.secret_key = 'carscrud-secret-2024'

appName = 'Car Data CRUD'
appType = 'Flask + Peewee + SQLite'

# ── Database ──────────────────────────────────────────────
database = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = database

class TBCars(BaseModel):
    carname  = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()

    class Meta:
        table_name = 'tbcars'

def create_tables():
    with database:
        database.create_tables([TBCars])

# ── Routes ─────────────────────────────────────────────────

@app.route('/')
def index():
    total = TBCars.select().count()
    cars  = TBCars.select().order_by(TBCars.id.desc()).limit(5)
    return render_template('index.html',
                           appName=appName, appType=appType,
                           total=total, latest_cars=cars)

# ── CREATE ─────────────────────────────────────────────────

@app.route('/create', methods=['GET'])
def create():
    return render_template('create.html', appName=appName, appType=appType)

@app.route('/create', methods=['POST'])
def create_save():
    carname  = request.form.get('carname',  '').strip()
    carbrand = request.form.get('carbrand', '').strip()
    carmodel = request.form.get('carmodel', '').strip()
    carprice = request.form.get('carprice', '').strip()

    if not all([carname, carbrand, carmodel, carprice]):
        flash('Semua field wajib diisi!', 'danger')
        return redirect(url_for('create'))

    TBCars.create(carname=carname, carbrand=carbrand,
                  carmodel=carmodel, carprice=carprice)
    flash(f'Mobil "{carname}" berhasil ditambahkan!', 'success')
    return redirect(url_for('read'))

# ── READ ───────────────────────────────────────────────────

@app.route('/read')
def read():
    search = request.args.get('q', '').strip()
    if search:
        rows = (TBCars.select()
                .where(
                    TBCars.carname.contains(search) |
                    TBCars.carbrand.contains(search) |
                    TBCars.carmodel.contains(search)
                )
                .order_by(TBCars.id))
    else:
        rows = TBCars.select().order_by(TBCars.id)
    return render_template('read.html',
                           appName=appName, appType=appType,
                           rows=rows, search=search)

# ── UPDATE ─────────────────────────────────────────────────

@app.route('/update/<int:car_id>', methods=['GET'])
def update(car_id):
    try:
        car = TBCars.get_by_id(car_id)
    except TBCars.DoesNotExist:
        flash('Data tidak ditemukan.', 'danger')
        return redirect(url_for('read'))
    return render_template('update.html',
                           appName=appName, appType=appType, car=car)

@app.route('/update/<int:car_id>', methods=['POST'])
def update_save(car_id):
    try:
        car = TBCars.get_by_id(car_id)
    except TBCars.DoesNotExist:
        flash('Data tidak ditemukan.', 'danger')
        return redirect(url_for('read'))

    carname  = request.form.get('carname',  '').strip()
    carbrand = request.form.get('carbrand', '').strip()
    carmodel = request.form.get('carmodel', '').strip()
    carprice = request.form.get('carprice', '').strip()

    if not all([carname, carbrand, carmodel, carprice]):
        flash('Semua field wajib diisi!', 'danger')
        return redirect(url_for('update', car_id=car_id))

    car.carname  = carname
    car.carbrand = carbrand
    car.carmodel = carmodel
    car.carprice = carprice
    car.save()

    flash(f'Data "{carname}" berhasil diperbarui!', 'success')
    return redirect(url_for('read'))

# ── DELETE ─────────────────────────────────────────────────

@app.route('/delete/<int:car_id>', methods=['POST'])
def delete(car_id):
    try:
        car = TBCars.get_by_id(car_id)
        name = car.carname
        car.delete_instance()
        flash(f'Mobil "{name}" berhasil dihapus!', 'success')
    except TBCars.DoesNotExist:
        flash('Data tidak ditemukan.', 'danger')
    return redirect(url_for('read'))

# ── DETAIL ─────────────────────────────────────────────────

@app.route('/detail/<int:car_id>')
def detail(car_id):
    try:
        car = TBCars.get_by_id(car_id)
    except TBCars.DoesNotExist:
        flash('Data tidak ditemukan.', 'danger')
        return redirect(url_for('read'))
    return render_template('detail.html',
                           appName=appName, appType=appType, car=car)

# ── Main ───────────────────────────────────────────────────

if __name__ == '__main__':
    create_tables()
    app.run(host='0.0.0.0', port=5010, debug=True)
