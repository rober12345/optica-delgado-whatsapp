import streamlit as st
from twilio.rest import Client
import os
import json

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Optica WhatsApp",
    layout="centered"
)

st.title("📲 Óptica – WhatsApp Pedido Listo")
st.divider()

# ---------------- TWILIO CONFIG ----------------
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
FROM_WHATSAPP = os.getenv("TWILIO_WHATSAPP_FROM")
CONTENT_SID = os.getenv("TWILIO_CONTENT_SID")

if not all([ACCOUNT_SID, AUTH_TOKEN, FROM_WHATSAPP, CONTENT_SID]):
    st.error("Twilio WhatsApp credentials are not configured.")
    st.stop()

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# ---------------- FORM ----------------
with st.form("whatsapp_form"):
    nombre = st.text_input("Nombre del Cliente")
    pedido = st.text_input("Número de Pedido")
    telefono = st.text_input(
        "Número de WhatsApp del Cliente",
        placeholder="+521234567890"
    )

    st.info(
        "Mensaje que recibirá el cliente:\n\n"
        "SU PEDIDO ESTA LISTO.\n"
        "PASE A NUESTRA OPTICA,\n"
        "POR SUS LENTES POR FAVOR."
    )

    enviar = st.form_submit_button("📤 Enviar WhatsApp")

# ---------------- SEND MESSAGE ----------------
if enviar:
    if not nombre or not pedido or not telefono:
        st.warning("Por favor complete todos los campos.")
    else:
        try:
            client.messages.create(
                from_=f"whatsapp:{FROM_WHATSAPP}",
                to=f"whatsapp:{telefono}",
                content_sid=CONTENT_SID,
                content_variables=json.dumps({
                    "1": pedido
                })
            )
            st.success(f"WhatsApp enviado correctamente a {nombre}")
        except Exception as e:
            st.error(f"Error enviando WhatsApp: {e}")
