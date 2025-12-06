from django.shortcuts import render, redirect
from .models import Pupilo, Tutor, Tutoria


# ========================
# Página de inicio
# ========================
def inicio(request):
    return render(request, "inicio.html")


# ========================
# Registro Pupilo
# ========================
def registrar_pupilo(request):
    if request.method == "POST":
        rut = request.POST["rut"]
        nombre = request.POST["nombre"]
        apellido = request.POST["apellido"]
        ramo = request.POST["ramo"]
        nivel = int(request.POST["nivel"])

        pupilo = Pupilo.objects.create(
            rut=rut,
            nombre=nombre,
            apellido=apellido,
            ramo_dificultad=ramo,
            nivel_dificultad=nivel
        )

        # Buscar tutor apto en ese ramo
        tutor = Tutor.objects.filter(ramo_tutor=ramo, tutor_apto=True).first()

        if tutor:
            Tutoria.objects.create(
                pupilo=pupilo,
                tutor=tutor,
                ramo=ramo
            )
            return render(request, "asignado_pupilo.html", {
                "nombre": nombre,
                "tutor": tutor,
                "ramo": ramo
            })

        return render(request, "registro_exitoso.html", {"nombre": nombre})

    return render(request, "registrar_pupilo.html")


# ========================
# Registro Tutor
# ========================
def registrar_tutor(request):
    if request.method == "POST":
        nombre = request.POST["nombre"]
        apellido = request.POST["apellido"]
        semestre = int(request.POST["semestre"])
        ramo = request.POST["ramo"]

        request.session["nombre_tutor"] = nombre
        request.session["apellido_tutor"] = apellido
        request.session["semestre_tutor"] = semestre
        request.session["ramo_tutor"] = ramo

        return redirect("quiz_tutor")

    return render(request, "registrar_tutor.html")


# ========================
# Quiz Tutor
# ========================
def quiz_tutor(request):
    if request.method == "POST":
        puntaje = 0
        respuestas_correctas = {
            "p1": "b",
            "p2": "a",
            "p3": "c",
            "p4": "a",
            "p5": "b",
            "p6": "d",
            "p7": "c",
            "p8": "a",
            "p9": "b",
            "p10": "d",
        }

        for key, value in respuestas_correctas.items():
            if request.POST.get(key) == value:
                puntaje += 1

        nombre = request.session.get("nombre_tutor")
        apellido = request.session.get("apellido_tutor")
        semestre = request.session.get("semestre_tutor")
        ramo = request.session.get("ramo_tutor")

        tutor_apto = puntaje >= 7

        tutor = Tutor.objects.create(
            nombre=nombre,
            apellido=apellido,
            semestre=semestre,
            ramo_tutor=ramo,
            puntaje_quiz=puntaje,
            tutor_apto=tutor_apto
        )

        # Buscar pupilo que necesite ayuda en el mismo ramo
        pupilo = Pupilo.objects.filter(ramo_dificultad=ramo, nivel_dificultad__gte=3).first()

        if tutor_apto and pupilo:
            Tutoria.objects.create(
                pupilo=pupilo,
                tutor=tutor,
                ramo=ramo
            )
            return render(request, "asignado_tutor.html", {
                "nombre": nombre,
                "pupilo": pupilo,
                "ramo": ramo,
                "puntaje": puntaje
            })

        return render(request, "resultado_quiz.html", {
            "nombre": nombre,
            "puntaje": puntaje,
            "tutor_apto": tutor_apto
        })

    return render(request, "quiz_tutor.html")


# ========================
# Resultado Quiz Tutor
# ========================
def resultado_quiz(request):
    return render(request, "resultado_quiz.html")
