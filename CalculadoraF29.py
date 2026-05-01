import streamlit as st
import time

# -----------------------------
# FORMATO PESOS CHILENOS
# -----------------------------
def pesos_chilenos(numero):
    numero = int(numero)
    return "$" + f"{numero:,}".replace(",", ".")

# -----------------------------
# CONFIG APP
# -----------------------------
st.set_page_config(page_title="F29 App", page_icon="🟣", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background-color: #4a2566;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("🟣 Calculadora F29 Educativa")

st.write("Ingresa los valores y aprende cómo se calcula el IVA paso a paso 💡")

# -----------------------------
# INPUTS (equivalente a TextInput Kivy)
# -----------------------------
debito = st.number_input("IVA ventas (débito fiscal)", min_value=0.0)
credito = st.number_input("IVA compras (crédito fiscal)", min_value=0.0)
debito_rec = st.number_input("Nota de débito", min_value=0.0)
credito_rec = st.number_input("Nota de crédito", min_value=0.0)
remanente = st.number_input("Remanente anterior", min_value=0.0)

# -----------------------------
# BOTÓN
# -----------------------------
if st.button("Calcular F29"):

    # -------------------------
    # LÓGICA (igual a tu Kivy)
    # -------------------------
    total_debito = debito + debito_rec
    total_credito = credito + credito_rec
    iva_final = total_debito - total_credito - remanente

    texto = f"""
Paso 1  
Débito fiscal (ventas): {pesos_chilenos(debito)}

Paso 2  
Nota de débito: {pesos_chilenos(debito_rec)}

Total débitos = {pesos_chilenos(total_debito)}

---

Paso 3  
Crédito fiscal (compras): {pesos_chilenos(credito)}

Paso 4  
Nota de crédito: {pesos_chilenos(credito_rec)}

Total créditos = {pesos_chilenos(total_credito)}

---

Paso 5  
Remanente anterior: {pesos_chilenos(remanente)}

---

Resultado final:
{pesos_chilenos(iva_final)}
"""

    # -------------------------
    # ANIMACIÓN TIPO ESCRITURA
    # -------------------------
    placeholder = st.empty()

    anim = ""
    for i in range(len(texto)):
        anim += texto[i]
        placeholder.markdown(anim)
        time.sleep(0.01)

    # -------------------------
    # RESULTADO FINAL
    # -------------------------
    st.markdown("---")

    if iva_final > 0:
        st.error(f"Debes pagar: {pesos_chilenos(iva_final)}")
    else:
        st.success(f"No pagas IVA. Remanente: {pesos_chilenos(abs(iva_final))}")