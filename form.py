import streamlit as st
st.title("Formulario de Registro Estudiantil IP-2026")
nombre = st.text_input("Nombre Completo")
edad = st.number_input("Edad", min_value=0, max_value=80)
carrera = st.selectbox("Carrera", ["Ingeniería de Sistemas", "Diseño web", "Derecho", "Arquitectura", "Administración de Empresas"])
comentarios = st.text_area("Comentarios Adicionales")
if st.button("Enviar"):
    st.write("datos registados:")
    st.write(f"Nombre completo: {nombre}")
    st.write(f"Edad del estudiante: {edad}")
    st.write(f"Carrera selecionada: {carrera}")
    st.write(f"Comentario: {comentarios}")
    st.success("¡formulario enviado con éxito")
    