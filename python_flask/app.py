from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def input_nilai():
    pesan = None
    if request.method == 'POST':
        # Ambil data dari form berdasarkan atribut name di HTML
        nama = request.form.get('nama')
        nilai = request.form.get('nilai')

        # Validasi sederhana
        if not nama or not nilai:
            pesan = "Mohon isi semua data."
        else:
            try:
                nilai = float(nilai)
                if nilai < 0 or nilai > 100:
                    pesan = "Nilai harus antara 0 sampai 100."
                else:
                    # Proses data (contoh: hanya buat pesan sukses)
                    pesan = f"Data berhasil diterima. Nama: {nama}, Nilai: {nilai}"
            except ValueError:
                pesan = "Nilai harus berupa angka."

    # Render halaman form dengan pesan
    return render_template('form_nilai.html', pesan=pesan)

if __name__ == '__main__':
    app.run(debug=True)
