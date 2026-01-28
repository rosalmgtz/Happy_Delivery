import secrets
import string

def generar_password_qa():
    while True: # Bucle para no salirte automáticamente
        print("\n--- GENERADOR DE PASSWORDS 'HAPPY DELIVERY' ---")
        print("1. Aleatorio (Para DB/Docker - Letras, Números, Símbolos)")
        print("2. Alfiler (PIN - Solo números)")
        print("3. Memorable (Frase - Fácil de recordar)")
        print("4. Salir")
        
        opcion = input("\nSelecciona una opción (1-4): ")
        
        if opcion == "4":
            print(" Saliendo del generador...")
            break # Aquí es donde realmente sales del programa

        try:
            if opcion == "1":
                long = int(input("Longitud (10-60): "))
                if 10 <= long <= 60:
                    caracteres = string.ascii_letters + string.digits + "._-!"
                    password = ''.join(secrets.choice(caracteres) for _ in range(long))
                    print(f"\n Password Aleatorio: {password}")
                else:
                    print("Error: La longitud debe estar entre 10 y 60.")

            elif opcion == "2":
                long = int(input(" Longitud del PIN (4-12): "))
                pin = ''.join(secrets.choice(string.digits) for _ in range(long))
                print(f"\n PIN generado: {pin}")

            elif opcion == "3":
                cant = int(input(" ¿Cuántas palabras quieres usar? (2-5): "))
                diccionario = ["Happy", "Delivery", "QA", "Test", "Data", "User", "Admin", "Moto", "Fast", "Safe"]
                frase = '-'.join(secrets.choice(diccionario) for _ in range(cant))
                print(f"\nFrase Memorable: {frase}{secrets.randbelow(99)}")

            else:
                print(" Opción no válida, intenta de nuevo.")

        except ValueError:
            print("Error: Por favor ingresa un número válido.")
        
        input("\nPresiona ENTER para volver al menú...") # El 'return' visual para no salirte

if __name__ == "__main__":
    generar_password_qa()