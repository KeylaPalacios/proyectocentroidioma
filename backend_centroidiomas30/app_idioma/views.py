from django.shortcuts import render, redirect, get_object_or_404
from .models import Idioma, Curso_Idioma, Estudiante_Idioma, Inscripcion_Idioma, Profesor_Idioma, Evaluacion_Idioma, Material_Didactico_Idioma
from .forms import IdiomaForm, Curso_IdiomaForm, Estudiante_IdiomaForm, Profesor_IdiomaForm, Inscripcion_IdiomaForm, Evaluacion_IdiomaForm, Material_Didactico_IdiomaForm

# Vistas para Idioma
def ver_idiomas(request):
    idiomas = Idioma.objects.all()
    return render(request, 'idiomas/ver_idiomas.html', {'idiomas': idiomas})

def agregar_idioma(request):
    if request.method == 'POST':
        form = IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_idiomas')
    else:
        form = IdiomaForm()
    return render(request, 'idiomas/agregar_idioma.html', {'form': form})

def actualizar_idioma(request, id):
    idioma = get_object_or_404(Idioma, pk=id)
    if request.method == 'POST':
        form = IdiomaForm(request.POST, instance=idioma)
        if form.is_valid():
            form.save()
            return redirect('ver_idiomas')
    else:
        form = IdiomaForm(instance=idioma)
    return render(request, 'idiomas/actualizar_idioma.html', {'form': form})

def borrar_idioma(request, id):
    idioma = get_object_or_404(Idioma, pk=id)
    if request.method == 'POST':
        idioma.delete()
        return redirect('ver_idiomas')
    return render(request, 'idiomas/borrar_idioma.html', {'idioma': idioma})

def ver_cursos_por_idioma(request, id):
    idioma = get_object_or_404(Idioma, pk=id)
    cursos = Curso_Idioma.objects.filter(id_idioma=idioma)
    return render(request, 'idiomas/ver_cursos_por_idioma.html', {'cursos': cursos, 'idioma': idioma})

# Vistas para Curso
def ver_cursos(request):
    cursos = Curso_Idioma.objects.all()
    return render(request, 'cursos/ver_cursos.html', {'cursos': cursos})

def agregar_curso(request):
    if request.method == 'POST':
        form = Curso_IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_cursos')
    else:
        form = Curso_IdiomaForm()
    return render(request, 'cursos/agregar_curso.html', {'form': form})

def actualizar_curso(request, id):
    curso = get_object_or_404(Curso_Idioma, pk=id)
    if request.method == 'POST':
        form = Curso_IdiomaForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            return redirect('ver_cursos')
    else:
        form = Curso_IdiomaForm(instance=curso)
    return render(request, 'cursos/actualizar_curso.html', {'form': form})

def borrar_curso(request, id):
    curso = get_object_or_404(Curso_Idioma, pk=id)
    if request.method == 'POST':
        curso.delete()
        return redirect('ver_cursos')
    return render(request, 'cursos/borrar_curso.html', {'curso': curso})

# Vistas para Estudiante
def ver_estudiantes(request):
    estudiantes = Estudiante_Idioma.objects.all()
    return render(request, 'estudiantes/ver_estudiantes.html', {'estudiantes': estudiantes})

def agregar_estudiante(request):
    if request.method == 'POST':
        form = Estudiante_IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_estudiantes')
    else:
        form = Estudiante_IdiomaForm()
    return render(request, 'estudiantes/agregar_estudiante.html', {'form': form})

def actualizar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante_Idioma, pk=id)
    if request.method == 'POST':
        form = Estudiante_IdiomaForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('ver_estudiantes')
    else:
        form = Estudiante_IdiomaForm(instance=estudiante)
    return render(request, 'estudiantes/actualizar_estudiante.html', {'form': form})

def borrar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante_Idioma, pk=id)
    if request.method == 'POST':
        estudiante.delete()
        return redirect('ver_estudiantes')
    return render(request, 'estudiantes/borrar_estudiante.html', {'est': estudiante})

def ver_inscripciones_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante_Idioma, pk=id)
    inscripciones = Inscripcion_Idioma.objects.filter(id_estudiante=estudiante)
    return render(request, 'estudiantes/ver_inscripciones_estudiante.html', {'inscripciones': inscripciones, 'estudiante': estudiante})

# Vistas para Profesor
def ver_profesores(request):
    profesores = Profesor_Idioma.objects.all()
    return render(request, 'profesores/ver_profesores.html', {'profesores': profesores})

def agregar_profesor(request):
    if request.method == 'POST':
        form = Profesor_IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_profesores')
    else:
        form = Profesor_IdiomaForm()
    return render(request, 'profesores/agregar_profesor.html', {'form': form})

def actualizar_profesor(request, id):
    profesor = get_object_or_404(Profesor_Idioma, pk=id)
    if request.method == 'POST':
        form = Profesor_IdiomaForm(request.POST, instance=profesor)
        if form.is_valid():
            form.save()
            return redirect('ver_profesores')
    else:
        form = Profesor_IdiomaForm(instance=profesor)
    return render(request, 'profesores/actualizar_profesor.html', {'form': form})

def borrar_profesor(request, id):
    profesor = get_object_or_404(Profesor_Idioma, pk=id)
    if request.method == 'POST':
        profesor.delete()
        return redirect('ver_profesores')
    return render(request, 'profesores/borrar_profesor.html', {'profesor': profesor})

def ver_cursos_impartidos(request, id):
    profesor = get_object_or_404(Profesor_Idioma, pk=id)
    inscripciones = Inscripcion_Idioma.objects.filter(id_profesor_asignado=profesor)
    return render(request, 'profesores/ver_cursos_impartidos.html', {'inscripciones': inscripciones, 'profesor': profesor})

# Vistas para Inscripcion
def ver_inscripciones(request):
    inscripciones = Inscripcion_Idioma.objects.all()
    return render(request, 'inscripciones/ver_inscripciones.html', {'inscripciones': inscripciones})

def agregar_inscripcion(request):
    if request.method == 'POST':
        form = Inscripcion_IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_inscripciones')
    else:
        form = Inscripcion_IdiomaForm()
    return render(request, 'inscripciones/agregar_inscripcion.html', {'form': form})

def actualizar_inscripcion(request, id):
    inscripcion = get_object_or_404(Inscripcion_Idioma, pk=id)
    if request.method == 'POST':
        form = Inscripcion_IdiomaForm(request.POST, instance=inscripcion)
        if form.is_valid():
            form.save()
            return redirect('ver_inscripciones')
    else:
        form = Inscripcion_IdiomaForm(instance=inscripcion)
    return render(request, 'inscripciones/actualizar_inscripcion.html', {'form': form})

def borrar_inscripcion(request, id):
    inscripcion = get_object_or_404(Inscripcion_Idioma, pk=id)
    if request.method == 'POST':
        inscripcion.delete()
        return redirect('ver_inscripciones')
    return render(request, 'inscripciones/borrar_inscripcion.html', {'inscripcion': inscripcion})

# Vistas para Evaluacion
def ver_evaluaciones(request):
    evaluaciones = Evaluacion_Idioma.objects.all()
    return render(request, 'evaluaciones/ver_evaluaciones.html', {'evaluaciones': evaluaciones})

def agregar_evaluacion(request):
    if request.method == 'POST':
        form = Evaluacion_IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_evaluaciones')
    else:
        form = Evaluacion_IdiomaForm()
    return render(request, 'evaluaciones/agregar_evaluacion.html', {'form': form})

def actualizar_evaluacion(request, id):
    evaluacion = get_object_or_404(Evaluacion_Idioma, pk=id)
    if request.method == 'POST':
        form = Evaluacion_IdiomaForm(request.POST, instance=evaluacion)
        if form.is_valid():
            form.save()
            return redirect('ver_evaluaciones')
    else:
        form = Evaluacion_IdiomaForm(instance=evaluacion)
    return render(request, 'evaluaciones/actualizar_evaluacion.html', {'form': form})

def borrar_evaluacion(request, id):
    evaluacion = get_object_or_404(Evaluacion_Idioma, pk=id)
    if request.method == 'POST':
        evaluacion.delete()
        return redirect('ver_evaluaciones')
    return render(request, 'evaluaciones/borrar_evaluacion.html', {'evaluacion': evaluacion})

# Vistas para Material Didactico
def ver_materiales(request):
    materiales = Material_Didactico_Idioma.objects.all()
    return render(request, 'materiales/ver_materiales.html', {'materiales': materiales})

def agregar_material(request):
    if request.method == 'POST':
        form = Material_Didactico_IdiomaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ver_materiales')
    else:
        form = Material_Didactico_IdiomaForm()
    return render(request, 'materiales/agregar_material.html', {'form': form})

def actualizar_material(request, id):
    material = get_object_or_404(Material_Didactico_Idioma, pk=id)
    if request.method == 'POST':
        form = Material_Didactico_IdiomaForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            return redirect('ver_materiales')
    else:
        form = Material_Didactico_IdiomaForm(instance=material)
    return render(request, 'materiales/actualizar_material.html', {'form': form})

def borrar_material(request, id):
    material = get_object_or_404(Material_Didactico_Idioma, pk=id)
    if request.method == 'POST':
        material.delete()
        return redirect('ver_materiales')
    return render(request, 'materiales/borrar_material.html', {'material': material})

def index(request):
    return render(request, 'index.html')
