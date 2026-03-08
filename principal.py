from biblioteca import Biblioteca
from libro import Libro
from usuario import Usuario


biblioteca = Biblioteca()

while True:

    print("\n===== SISTEMA DE BIBLIOTECA DIGITAL =====")
    print("1. Agregar libro")
    print("2. Eliminar libro")
    print("3. Registrar usuario")
    print("4. Eliminar usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Buscar libro por título")
    print("8. Buscar libro por autor")
    print("9. Buscar libro por categoría")
    print("10. Ver libros prestados de un usuario")
    print("0. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        titulo = input("Título: ")
        autor = input("Autor: ")
        categoria = input("Categoría: ")
        isbn = input("ISBN: ")

        libro = Libro(titulo, autor, categoria, isbn)
        biblioteca.agregar_libro(libro)

    elif opcion == "2":

        isbn = input("ISBN del libro: ")
        biblioteca.eliminar_libro(isbn)

    elif opcion == "3":

        nombre = input("Nombre: ")
        user_id = int(input("ID: "))

        usuario = Usuario(nombre, user_id)
        biblioteca.registrar_usuario(usuario)

    elif opcion == "4":

        user_id = int(input("ID del usuario: "))
        biblioteca.eliminar_usuario(user_id)

    elif opcion == "5":

        user_id = int(input("ID del usuario: "))
        isbn = input("ISBN del libro: ")
        biblioteca.prestar_libro(user_id, isbn)

    elif opcion == "6":

        user_id = int(input("ID del usuario: "))
        isbn = input("ISBN del libro: ")
        biblioteca.devolver_libro(user_id, isbn)

    elif opcion == "7":

        titulo = input("Título: ")
        biblioteca.buscar_por_titulo(titulo)

    elif opcion == "8":

        autor = input("Autor: ")
        biblioteca.buscar_por_autor(autor)

    elif opcion == "9":

        categoria = input("Categoría: ")
        biblioteca.buscar_por_categoria(categoria)

    elif opcion == "10":

        user_id = int(input("ID del usuario: "))

        if user_id in biblioteca.usuarios:
            biblioteca.usuarios[user_id].listar_libros()
        else:
            print("Usuario no encontrado.")

    elif opcion == "0":

        print("Saliendo...")
        break

    else:
        print("Opción inválida.")