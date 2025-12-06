from django.db import models

# PUPILOS (Estudiantes que necesitan ayuda)
class Pupilo(models.Model):
    rut = models.CharField(max_length=12, primary_key=True)
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    carrera = models.CharField(max_length=80, default="Analista Programador")
    ramo_dificultad = models.CharField(max_length=100)
    nivel_dificultad = models.IntegerField()

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.rut}"


# TUTORES (Estudiantes que enseñan)
class Tutor(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    semestre = models.IntegerField()
    ramo_tutor = models.CharField(max_length=100)
    puntaje_quiz = models.IntegerField(default=0)
    tutor_apto = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


# TUTORIAS (Asignaciones automáticas)
class Tutoria(models.Model):
    pupilo = models.ForeignKey(Pupilo, on_delete=models.CASCADE)
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE)
    ramo = models.CharField(max_length=100)
    estado = models.CharField(max_length=20, default="Pendiente")

    def __str__(self):
        return f"{self.ramo} - {self.pupilo} / {self.tutor}"
