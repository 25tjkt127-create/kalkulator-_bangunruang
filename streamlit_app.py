import streamlit as st
import math

st.title("Kalkulator Bangun Ruang")
st.write("Pilih bangun ruang dan masukkan ukurannya untuk menghitung volume dan luas permukaan.")

bangun = st.selectbox(
    "Pilih Bangun Ruang",
    ["Kubus", "Balok", "Bola", "Tabung", "Kerucut"]
)

if bangun == "Kubus":
    s = st.number_input("Masukkan sisi (s)", min_value=0.0)
    if st.button("Hitung"):
        volume = s ** 3
        luas = 6 * s * s
        st.success(f"Volume Kubus: {volume}")
        st.success(f"Luas Permukaan Kubus: {luas}")

elif bangun == "Balok":
    p = st.number_input("Masukkan panjang (p)", min_value=0.0)
    l = st.number_input("Masukkan lebar (l)", min_value=0.0)
    t = st.number_input("Masukkan tinggi (t)", min_value=0.0)
    if st.button("Hitung"):
        volume = p * l * t
        luas = 2 * (p*l + p*t + l*t)
        st.success(f"Volume Balok: {volume}")
        st.success(f"Luas Permukaan Balok: {luas}")

elif bangun == "Bola":
    r = st.number_input("Masukkan jari-jari (r)", min_value=0.0)
    if st.button("Hitung"):
        volume = 4/3 * math.pi * r**3
        luas = 4 * math.pi * r**2
        st.success(f"Volume Bola: {volume}")
        st.success(f"Luas Permukaan Bola: {luas}")

elif bangun == "Tabung":
    r = st.number_input("Masukkan jari-jari (r)", min_value=0.0)
    t = st.number_input("Masukkan tinggi (t)", min_value=0.0)
    if st.button("Hitung"):
        volume = math.pi * r**2 * t
        luas = 2 * math.pi * r * (r + t)
        st.success(f"Volume Tabung: {volume}")
        st.success(f"Luas Permukaan Tabung: {luas}")

elif bangun == "Kerucut":
    r = st.number_input("Masukkan jari-jari (r)", min_value=0.0)
    t = st.number_input("Masukkan tinggi (t)", min_value=0.0)
    if st.button("Hitung"):
        s = math.sqrt(r**2 + t**2)  # garis pelukis
        volume = 1/3 * math.pi
