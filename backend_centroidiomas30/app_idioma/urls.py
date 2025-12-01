from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('agregar_idioma/', views.agregar_idioma, name='agregar_idioma'),
    path('ver_idiomas/', views.ver_idiomas, name='ver_idiomas'),
    path('actualizar_idioma/<int:id>/', views.actualizar_idioma, name='actualizar_idioma'),
    path('borrar_idioma/<int:id>/', views.borrar_idioma, name='borrar_idioma'),
    path('idiomas/<int:id>/cursos/', views.ver_cursos_por_idioma, name='ver_cursos_por_idioma'),

    path('agregar_curso/', views.agregar_curso, name='agregar_curso'),
    path('ver_cursos/', views.ver_cursos, name='ver_cursos'),
    path('actualizar_curso/<int:id>/', views.actualizar_curso, name='actualizar_curso'),
    path('borrar_curso/<int:id>/', views.borrar_curso, name='borrar_curso'),

    path('agregar_estudiante/', views.agregar_estudiante, name='agregar_estudiante'),
    path('ver_estudiantes/', views.ver_estudiantes, name='ver_estudiantes'),
    path('actualizar_estudiante/<int:id>/', views.actualizar_estudiante, name='actualizar_estudiante'),
    path('borrar_estudiante/<int:id>/', views.borrar_estudiante, name='borrar_estudiante'),
    path('estudiantes/<int:id>/inscripciones/', views.ver_inscripciones_estudiante, name='ver_inscripciones_estudiante'),

    path('ver_profesores/', views.ver_profesores, name='ver_profesores'),
    path('agregar_profesor/', views.agregar_profesor, name='agregar_profesor'),
    path('actualizar_profesor/<int:id>/', views.actualizar_profesor, name='actualizar_profesor'),
    path('borrar_profesor/<int:id>/', views.borrar_profesor, name='borrar_profesor'),
    path('profesores/<int:id>/cursos/', views.ver_cursos_impartidos, name='ver_cursos_impartidos'),

    path('ver_inscripciones/', views.ver_inscripciones, name='ver_inscripciones'),
    path('agregar_inscripcion/', views.agregar_inscripcion, name='agregar_inscripcion'),
    path('actualizar_inscripcion/<int:id>/', views.actualizar_inscripcion, name='actualizar_inscripcion'),
    path('borrar_inscripcion/<int:id>/', views.borrar_inscripcion, name='borrar_inscripcion'),

    path('ver_evaluaciones/', views.ver_evaluaciones, name='ver_evaluaciones'),
    path('agregar_evaluacion/', views.agregar_evaluacion, name='agregar_evaluacion'),
    path('actualizar_evaluacion/<int:id>/', views.actualizar_evaluacion, name='actualizar_evaluacion'),
    path('borrar_evaluacion/<int:id>/', views.borrar_evaluacion, name='borrar_evaluacion'),

    path('ver_materiales/', views.ver_materiales, name='ver_materiales'),
    path('agregar_material/', views.agregar_material, name='agregar_material'),
    path('actualizar_material/<int:id>/', views.actualizar_material, name='actualizar_material'),
    path('borrar_material/<int:id>/', views.borrar_material, name='borrar_material'),
]
