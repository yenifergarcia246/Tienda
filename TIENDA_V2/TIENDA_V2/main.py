from sistema import Sistema

def menu():
    sistema = Sistema()

    #Inicialización del sistema
    # Aquí creamos una instancia de la clase Sistema, que será la encargada
    # de manejar todos los registros de clientes, productos, proveedores, etc.

     # Menú principal (bucle)
    # Este bucle se repite hasta que el usuario elija salir.
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Registrar Cliente")
        print("2. Listar Clientes")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        # Registramos un cliente
        # Si el usuario elige la opción 1, pedimos los datos del cliente,
        # llamamos al método registrar_cliente del sistema y mostramos el resultado.
        if opcion == "1":
            id_cliente = input("ID Cliente: ")
            nombre = input("Nombre: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            cliente = sistema.registrar_cliente(id_cliente, nombre, direccion, telefono)
            print(f"Cliente registrado: {cliente}")

        # Listar clientes y ver detalle
        # Si el usuario elige la opción 2, mostramos el contenido del CSV en un DataFrame.
        # Luego, el usuario puede seleccionar una fila para ver sus detalles completos.
        elif opcion == "2":
            df = sistema.listar_csv("clientes")
            if not df.empty:
                idx = int(input("Seleccione índice para ver detalle: "))
                if 0 <= idx < len(df):
                    print("\n--- DETALLE ---")
                    print(df.iloc[idx])

        elif opcion == "3":
            print("Saliendo...")
            break
        
        # Si el usuario ingresa algo que no es 1, 2 o 3, mostramos un mensaje de error.
        else:
            print("Opción inválida. Intente de nuevo.")


# Punto de entrada del programa: Se ejecuta la función menú cuando ejecutamos el script.
if __name__ == "__main__":
    menu()
