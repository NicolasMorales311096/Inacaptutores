from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('admin/', admin.site.urls),
    path('pupilo/', views.registrar_pupilo, name='registrar_pupilo'),
    path('tutor/', views.registrar_tutor, name='registrar_tutor'),
    path('quiz/', views.quiz_tutor, name='quiz_tutor'),
    path('resultado_quiz/', views.resultado_quiz, name='resultado_quiz'),
]
