import subprocess
import os
import sys
import logging

# Configuración de logging para que se vea profesional
logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')

def run_command(command):
    """Ejecuta un comando en la terminal y devuelve el resultado."""
    try:
        result = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
        return result.decode('utf-8').strip()
    except subprocess.CalledProcessError as e:
        return f"Error: {e.output.decode('utf-8').strip()}"

def health_check():
    """Función que realiza el diagnóstico del ambiente."""
    logging.info("="*40)
    logging.info("EJECUTANDO DIAGNÓSTICO DE AMBIENTE")
    logging.info("="*40)

    # 1. Rama Git
    branch = run_command("git rev-parse --abbrev-ref HEAD")
    logging.info(f"Rama actual: {branch}")

    # 2. Status de Git
    status = run_command("git status --short")
    if not status:
        logging.info("Git: Todo guardado (Working tree clean)")
    else:
        logging.warning(f"Git: Cambios pendientes:\n{status}")

    # 3. Behave
    behave_v = run_command("behave --version")
    logging.info(f"Behave: {behave_v}")

    # 4. Base de Datos
    db_path = "database/entregas_datos.db"
    if os.path.exists(db_path):
        logging.info(f"SQL DB: Encontrada en {db_path}")
    else:
        logging.error("SQL DB: No encontrada")
    logging.info("="*40)

def menu_interactivo():
    """Menú principal interactivo."""
    while True:
        print("\n--- 🛠️  PANEL DE CONTROL QA ---")
        print("1. Ejecutar Health Check (Diagnóstico)")
        print("2. Ver historial de Commits (Log)")
        print("3. Ejecutar Pruebas de Gherkin (Behave)")
        print("4. Sincronizar con GitHub (Push)")
        print("5. Salir")
        
        opcion = input("\nSelecciona una opción: ")

        if opcion == "1":
            health_check()
        elif opcion == "2":
            logging.info("Mostrando últimos 5 commits...")
            print(run_command("git log -5 --oneline"))
        elif opcion == "3":
            logging.info("Ejecutando pruebas Behave...")
            # Aquí usamos 'print' directamente para ver el resultado de las pruebas
            print(run_command("behave"))
        elif opcion == "4":
            confirmar = input("¿Estás seguro de subir cambios a GitHub? (s/n): ")
            if confirmar.lower() == 's':
                logging.info("Subiendo cambios...")
                print(run_command("git push origin develop"))
        elif opcion == "5":
            logging.info("¡Suerte con el testing! Saliendo...")
            break
        else:
            logging.error("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    menu_interactivo()