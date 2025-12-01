from django.db import models

# Grupo 30: Sistema de GestiÃ³n de Centro de Idiomas

class Idioma(models.Model):
    id_idioma = models.AutoField(primary_key=True)
    nombre_idioma = models.CharField(max_length=50)
    familia_linguistica = models.CharField(max_length=50)
    nivel_dificultad_promedio = models.CharField(max_length=20)
    num_hablantes_estimado = models.BigIntegerField()
    es_popular = models.BooleanField()

    def __str__(self):
        return self.nombre_idioma

class Estudiante_Idioma(models.Model):
    id_estudiante = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    idioma_nativo = models.CharField(max_length=50)
    fecha_inscripcion = models.DateField()
    nivel_conocimiento_idioma = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Profesor_Idioma(models.Model):
    id_profesor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20)
    idioma_enseñanza = models.ForeignKey(Idioma, on_delete=models.SET_NULL, null=True, blank=True)
    nivel_dominio = models.CharField(max_length=50)
    fecha_contratacion = models.DateField()
    salario_hora = models.DecimalField(max_digits=5, decimal_places=2)
    nacionalidad = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Curso_Idioma(models.Model):
    id_curso = models.AutoField(primary_key=True)
    nombre_curso = models.CharField(max_length=100)
    id_idioma = models.ForeignKey(Idioma, on_delete=models.CASCADE, db_column='id_idioma')
    nivel_curso = models.CharField(max_length=50)
    duracion_semanas = models.IntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    cupo_maximo = models.IntegerField()
    horario_clase = models.CharField(max_length=100)
    material_incluido = models.TextField()
    fecha_inicio_oferta = models.DateField()

    def __str__(self):
        return self.nombre_curso

class Inscripcion_Idioma(models.Model):
    id_inscripcion = models.AutoField(primary_key=True)
    id_estudiante = models.ForeignKey(Estudiante_Idioma, on_delete=models.CASCADE, db_column='id_estudiante')
    id_curso = models.ForeignKey(Curso_Idioma, on_delete=models.CASCADE, db_column='id_curso')
    fecha_inscripcion = models.DateField()
    estado_inscripcion = models.CharField(max_length=50)
    nota_final_curso = models.DecimalField(max_digits=4, decimal_places=2, null=True, blank=True)
    fecha_finalizacion = models.DateField(null=True, blank=True)
    id_profesor_asignado = models.ForeignKey(Profesor_Idioma, on_delete=models.SET_NULL, null=True, blank=True, db_column='id_profesor_asignado')

    def __str__(self):
        return f"Inscripción {self.id_inscripcion} - {self.id_estudiante}"

class Evaluacion_Idioma(models.Model):
    id_evaluacion = models.AutoField(primary_key=True)
    id_inscripcion = models.ForeignKey(Inscripcion_Idioma, on_delete=models.CASCADE, db_column='id_inscripcion')
    tipo_evaluacion = models.CharField(max_length=50)
    fecha_evaluacion = models.DateField()
    puntaje_obtenido = models.DecimalField(max_digits=5, decimal_places=2)
    ponderacion = models.DecimalField(max_digits=3, decimal_places=2)
    comentarios_profesor = models.TextField()
    habilidades_evaluadas = models.TextField()

    def __str__(self):
        return f"Evaluación {self.id_evaluacion} para {self.id_inscripcion}"

class Material_Didactico_Idioma(models.Model):
    id_material = models.AutoField(primary_key=True)
    id_curso = models.ForeignKey(Curso_Idioma, on_delete=models.CASCADE, db_column='id_curso')
    tipo_material = models.CharField(max_length=100)
    descripcion_material = models.TextField()
    enlace_material = models.URLField()

    def __str__(self):
        return self.descripcion_material
