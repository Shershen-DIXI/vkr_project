import streamlit as st

st.set_page_config(page_title="Анализ чертежей", layout="wide")

st.title("Система верификации чертежей по ГОСТ")
st.write("MVP версия: загрузка файла и анализ.")

# Боковая панель
with st.sidebar:
    st.header("Настройки")
    st.info("Здесь будут настройки агента.")

# Основная область
uploaded_file = st.file_uploader("Загрузите чертеж (PDF, PNG, JPG)", type=["pdf", "png", "jpg", "jpeg"])

if uploaded_file is not None:
    st.success(f"Файл {uploaded_file.name} успешно загружен!")
    st.image(uploaded_file, caption="Исходный чертеж", use_column_width=True)
    
    if st.button("Запустить анализ"):
        st.warning("Модуль CV/OCR в разработке...")