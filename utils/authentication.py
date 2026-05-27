import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

def get_users_from_env():
    user_1 = os.getenv("USER_1")
    password_1 = os.getenv("PASSWORD_1")

    user_2 = os.getenv("USER_2")
    password_2 = os.getenv("PASSWORD_2")

    user_dict = {}

    if user_1 and password_1:
        user_dict[user_1] = password_1

    if user_2 and password_2:
        user_dict[user_2] = password_2

    return user_dict


def check_password():
    user_dict = get_users_from_env()

    def password_entered():
        username = st.session_state.get("username")
        password = st.session_state.get("password")

        if username in user_dict and password == user_dict[username]:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    sb1 = st.sidebar.empty()
    sb2 = st.sidebar.empty()
    sb3 = st.sidebar.empty()

    if "password_correct" not in st.session_state:
        sb1.text_input("Usuario", key="username")
        sb2.text_input(
            "Contraseña",
            type="password",
            on_change=password_entered,
            key="password"
        )
        return False

    elif not st.session_state["password_correct"]:
        sb1.text_input("Usuario", key="username")
        sb2.text_input(
            "Contraseña",
            type="password",
            on_change=password_entered,
            key="password"
        )
        sb3.error("😕 Usuario desconocido o contraseña errónea")
        return False

    else:
        sb3.success("Datos ingresados correctamente")
        return True


def get_user():
    return st.session_state.get("username")