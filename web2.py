from flask import Flask, render_template, request
# Membuat objek aplikasi Flask
app = Flask(__name__)

# Route untuk halaman utama
# Akan diakses saat membuka http://localhost:5000/
@app.route("/")
def index():
    # Menampilkan file index.html
    return render_template("index.html")

# Route untuk halaman input nama
# Akan diakses saat membuka http://localhost:5000/inputnama
@app.route("/inputnama")
def index2():
    # Menampilkan file index2.html (biasanya berisi form input)
    return render_template("index2.html")

# Route untuk menampilkan nama yang diinput
# Akan diakses melalui http://localhost:5000/tampilnama
@app.route("/tampilnama")
def index3():
    # Mengambil parameter 'nama_mhs' dari URL (GET method)
    # Jika tidak ada, maka nilainya 'nilai default'
    name = request.args.get("nama_mhs", "nilai default")

    # Mengirim data name ke index3.html
    # name2 adalah nama variabel yang dipakai di HTML
    return render_template("index3.html", name2=name)

# Mengecek apakah file ini dijalankan sebagai program utama
if __name__ == '__main__':
    app.run(debug=True)
