# Clase que representa un libro

class Libro:

    def __init__(self, titulo, autor, categoria, isbn):
        # Tupla para almacenar título y autor (datos inmutables)
        self.info = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn

    def obtener_titulo(self):
        return self.info[0]

    def obtener_autor(self):
        return self.info[1]

    def __str__(self):
        return f"Título: {self.info[0]}, Autor: {self.info[1]}, Categoría: {self.categoria}, ISBN: {self.isbn}"