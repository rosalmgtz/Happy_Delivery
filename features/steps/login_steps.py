from behave import given, when, then
import sqlite3
import os
from dotenv import load_dotenv

# Cargamos el archivo .env para obtener la ruta de la base de datos
dotenv_path = os.path.join(os.path.dirname(__file__), '../..', '.env')
load_dotenv(dotenv_path)

# Función auxiliar para obtener la ruta de la base de datos
def get_db_path():
    return os.path.join(os.path.dirname(__file__), '../..', os.getenv("SQL_DB_PATH"))

# ---------------------------
# GIVEN (precondiciones)
# ---------------------------

@given('the user "{email}" exists in the database')
def step_user_exists(context, email):
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()
    cursor.execute("SELECT email FROM usuarios WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()

    assert user is not None, f"User {email} not found in database"
    context.user_email = email
    context.user_exists = True

@given('the user "{email}" does not exist in the database')
def step_user_not_exists(context, email):
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()
    cursor.execute("SELECT email FROM usuarios WHERE email = ?", (email,))
    user = cursor.fetchone()
    conn.close()

    assert user is None, f"User {email} unexpectedly exists in database"
    context.user_email = email
    context.user_exists = False
    context.login_success = False  # Forzamos fallo

# ---------------------------
# WHEN (acciones)
# ---------------------------

@when('I enter the password "{password}"')
def step_enter_password(context, password):
    context.password = password

    if context.user_exists:
        conn = sqlite3.connect(get_db_path())
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM usuarios WHERE email = ?", (context.user_email,))
        stored_password = cursor.fetchone()[0]
        conn.close()

        context.login_success = (stored_password == password)
    else:
        # Si el usuario no existe, el login siempre falla
        context.login_success = False

# ---------------------------
# THEN (resultados esperados)
# ---------------------------

@then('the system should allow me access')
def step_access_allowed(context):
    assert context.login_success is True, "❌ Access denied: password mismatch or user not found"
    print(f"\n✅ Access granted for: {context.user_email}")

@then('the system should deny access')
def step_access_denied(context):
    assert context.login_success is False, "⚠️ Access was incorrectly granted"
    print(f"\n❌ Access denied for: {context.user_email}")