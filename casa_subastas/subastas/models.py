from django.db import models

class Curador(models.Model):
    id = models.AutoField(primary_key=True)
    cedula = models.CharField(max_length=10)
    apellido = models.CharField(max_length=150)
    nombre = models.CharField(max_length=150)
    especialidad = models.CharField(max_length=150)
    correo = models.EmailField()

    def __str__(self):
        fila = "{0}: {1} {2} ({3})"
        return fila.format(self.cedula, self.apellido, self.nombre, self.especialidad)


class Coleccionista(models.Model):
    id = models.AutoField(primary_key=True)
    cedula = models.CharField(max_length=10)
    apellido = models.CharField(max_length=150)
    nombre = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()

    def __str__(self):
        fila = "{0}: {1} {2}"
        return fila.format(self.cedula, self.apellido, self.nombre)


class Lote(models.Model):
    id = models.AutoField(primary_key=True)
    codigo_catalogo = models.CharField(max_length=20)
    titulo_obra = models.CharField(max_length=200)
    autor_epoca = models.CharField(max_length=150)
    precio_base = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField()
    curador = models.ForeignKey(Curador, on_delete=models.CASCADE)

    def __str__(self):
        fila = "[{0}] {1} - Base: ${2}"
        return fila.format(self.codigo_catalogo, self.titulo_obra, self.precio_base)


class Puja(models.Model):
    id = models.AutoField(primary_key=True)
    lote = models.ForeignKey(Lote, on_delete=models.CASCADE)
    coleccionista = models.ForeignKey(Coleccionista, on_delete=models.CASCADE)
    monto_ofertado = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_puja = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        fila = "{0} ofertó ${1} por {2}"
        return fila.format(self.coleccionista.apellido, self.monto_ofertado, self.lote.codigo_catalogo)