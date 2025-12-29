import streamlit as st
import pandas as pd

# Title
st.title("Kesehatan Mental di Indonesia")

# Header
st.header("Mengapa Kesehatan Mental Penting?")

# Subheader
st.subheader("Statistik dan Informasi Terkini")

# Caption
st.caption("Data berikut bersifat ilustratif untuk tujuan edukasi.")

# Code snippet
st.code("""
import pandas as pd
import streamlit as st
""", language='python')

# Text paragraph
st.write("""
Kesehatan mental adalah bagian penting dari kesejahteraan masyarakat. 
Di Indonesia, masih banyak tantangan seperti stigma sosial dan keterbatasan akses layanan psikologis. 
Berikut adalah data ilustratif mengenai prevalensi gangguan mental dan akses layanan di beberapa provinsi.
""")

# Data display - Table
data = {
    "Provinsi": ["DKI Jakarta", "Jawa Barat", "Jawa Timur", "Sumatera Utara", "Bali"],
    "Prevalensi Gangguan Mental (%)": [15.2, 12.5, 13.1, 11.8, 10.3],
    "Akses Layanan (%)": [65, 45, 50, 40, 70]
}
df = pd.DataFrame(data)
st.dataframe(df)

# Data display - Chart using Streamlit native chart
st.subheader("Visualisasi Data")
st.bar_chart(df.set_index("Provinsi")[["Prevalensi Gangguan Mental (%)", "Akses Layanan (%)"]])
