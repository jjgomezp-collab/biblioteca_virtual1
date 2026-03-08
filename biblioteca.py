from libro import Libro
from usuario import Usuario


class Biblioteca:

    def __init__(self):
        self.libros = {}
        self.usuarios = {}
        self.ids_usuarios = set()

    def agregar_libro(self, libro):
        if libro.isbn in self.libros:
            print("El libro ya existe.")
        else:
            self.libros[libro.isbn] = libro
            print("Libro agregado.")

    def eliminar_libro(self, isbn):
        if isbn in self.libros:
            del self.libros[isbn]
            print("Libro eliminado.")
        else:
            print("Libro no encontrado.")

    def registrar_usuario(self, usuario):
        if usuario.user_id in self.ids_usuarios:
            print("ID ya registrado.")
        else:
            self.usuarios[usuario.user_id] = usuario
            self.ids_usuarios.add(usuario.user_id)
            print("Usuario registrado.")

    def eliminar_usuario(self, user_id):
        if user_id in self.usuarios:
            del self.usuarios[user_id]
            self.ids_usuarios.remove(user_id)
            print("Usuario eliminado.")
        else:
            print("Usuario no encontrado.")

    def prestar_libro(self, user_id, isbn):
        if isbn not in self.libros:
            print("Libro no disponible.")
            return

        if user_id not in self.usuarios:
            print("Usuario no existe.")
            return

        libro = self.libros.pop(isbn)
        usuario = self.usuarios[user_id]
        usuario.prestar_libro(libro)
        print("Libro prestado.")

    def devolver_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("Usuario no existe.")
            return

        usuario = self.usuarios[user_id]
        libro = usuario.devolver_libro(isbn)

        if libro:
            self.libros[isbn] = libro
            print("Libro devuelto.")
        else:
            print("El usuario no tenía ese libro.")

    def buscar_por_titulo(self, titulo):
        for libro in self.libros.values():
            if libro.obtener_titulo().lower() == titulo.lower():
                print(libro)

    def buscar_por_autor(self, autor):
        for libro in self.libros.values():
            if libro.obtener_autor().lower() == autor.lower():
                print(libro)

    def buscar_por_categoria(self, categoria):
        for libro in self.libros.values():
            if libro.categoria.lower() == categoria.lower():
                print(libro)