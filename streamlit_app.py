import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ======================
# JUDUL APLIKASI
# ======================
st.title("Visualisasi Data Kesehatan Mental di Indonesia")

# ======================
# PARAGRAF PENJELASAN
# ======================
st.write(
    "Aplikasi ini dibuat untuk menampilkan visualisasi data kesehatan mental di Indonesia "
    "menggunakan Streamlit. Data disajikan dalam bentuk tabel dan grafik agar lebih mudah "
    "dipahami. Selain itu, aplikasi ini juga menampilkan potongan kode program sebagai "
    "bagian dari dokumentasi dan pembelajaran visualisasi data."
)

# ======================
# DATAFRAME
# ======================
data = {
    "Indikator": [
        "Depresi Nasional",
        "Gangguan Mental Umum",
        "Jawa Barat (tertinggi)",
        "ODGJ",
        "Masalah Psikologis Wanita"
    ],
    "Nilai": [1.4, 2.0, 4.4, 450, 55]
}

df = pd.DataFrame(data)

st.subheader("Tabel Data Kesehatan Mental")
st.dataframe(df)

# ======================
# CHART
# ======================
st.subheader("Grafik Kesehatan Mental di Indonesia")

fig, ax = plt.subplots()
ax.bar(df["Indikator"], df["Nilai"])
ax.set_xlabel("Indikator")
ax.set_ylabel("Nilai")
ax.set_title("Grafik Indikator Kesehatan Mental")
plt.xticks(rotation=30, ha="right")

st.pyplot(fig)

# ======================
# CAPTION
# ======================
st.caption(
    "Sumber data: Riskesdas Kementerian Kesehatan RI dan survei nasional terkait kesehatan mental."
)

# ======================
# MENAMPILKAN KODE DENGAN st.code()
# ======================
st.subheader("Contoh Kode Visualisasi")

code = """
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.bar(df["Indikator"], df["Nilai"])
ax.set_title("Grafik Kesehatan Mental di Indonesia")
plt.xticks(rotation=30)

st.pyplot(fig)
"""

st.code(code, language="python")

# ======================
# PENUTUP
# ======================
st.write(
    "Dengan adanya visualisasi dan potongan kode ini, diharapkan pengguna dapat "
    "memahami proses pembuatan grafik serta pentingnya visualisasi data dalam "
    "menganalisis permasalahan kesehatan mental."
)

st.caption("© 2025 | Visualisasi Data Kesehatan Mental Indonesia")
st.text('ini adalah tentang kesehatan mental')