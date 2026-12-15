class Libro:
    """Representa un libro disponible en una biblioteca."""

    def __init__(self, titulo, autor, numero_paginas):
        self.titulo = titulo
        self.autor = autor
        self.numero_paginas = numero_paginas
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f'Se prestó el libro "{self.titulo}".')
        else:
            print(f'El libro "{self.titulo}" ya está prestado.')

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f'Se devolvió el libro "{self.titulo}".')
        else:
            print(f'El libro "{self.titulo}" ya estaba disponible.')

    def mostrar_informacion(self):
        estado = "Disponible" if self.disponible else "Prestado"
        print(
            f'Título: {self.titulo}\n'
            f'Autor: {self.autor}\n'
            f'Número de páginas: {self.numero_paginas}\n'
            f'Estado: {estado}\n'
        )


if __name__ == "__main__":
    libro_uno = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro_dos = Libro("El Principito", "Antoine de Saint-Exupéry", 96)

    libro_uno.mostrar_informacion()
    libro_dos.mostrar_informacion()

    libro_uno.prestar()
    libro_uno.mostrar_informacion()
    libro_uno.devolver()
    libro_uno.mostrar_informacion()
