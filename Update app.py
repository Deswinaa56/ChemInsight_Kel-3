import streamlit as st
import math

st.set_page_config(
    page_title="ChemInsight",
    page_icon="🧪",
    layout="centered"
)

st.title("🧪 ChemInsight")
st.subheader("Perhitungan Parameter Kimia")

menu = st.selectbox(
    "Pilih Perhitungan",
    [
        "Perhitungan pH",
        "Perhitungan Molaritas",
        "Analisis Titrasi"
    ]
)

# ======================
# PERHITUNGAN pH
# ======================

if menu == "Perhitungan pH":

    st.header("Perhitungan pH")

    konsentrasi = st.number_input(
        "Masukkan Konsentrasi H+ (M)",
        min_value=0.0000001,
        format="%f"
    )

    if st.button("Hitung pH"):

        ph = -math.log10(konsentrasi)

        st.success(f"Nilai pH = {ph:.2f}")

# ======================
# MOLARITAS
# ======================

elif menu == "Perhitungan Molaritas":

    st.header("Perhitungan Molaritas")

    massa = st.number_input("Massa zat (gram)")
    mr = st.number_input("Mr zat")
    volume = st.number_input("Volume larutan (mL)")

    if st.button("Hitung Molaritas"):

        if mr != 0 and volume != 0:

            mol = massa / mr

            molaritas = mol / (volume / 1000)

            st.success(f"Molaritas = {molaritas:.2f} M")

        else:

            st.error("Mr dan volume tidak boleh 0")

# ======================
# TITRASI
# ======================

elif menu == "Analisis Titrasi":

    st.header("Analisis Titrasi")

    m1 = st.number_input("Molaritas Larutan 1")
    v1 = st.number_input("Volume Larutan 1")
    v2 = st.number_input("Volume Larutan 2")

    if st.button("Hitung Titrasi"):

        if v2 != 0:

            m2 = (m1 * v1) / v2

            st.success(f"Molaritas Larutan 2 = {m2:.2f} M")

        else:

            st.error("Volume larutan 2 tidak boleh 0")
