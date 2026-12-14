from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Curador, Coleccionista, Lote, Puja
from django.contrib import messages

def home(request):
    curadoresBdd = Curador.objects.all()
    return render(request, "lotes/listadoLotes.html", {'curadores': curadoresBdd})

def apiLotes(request):
    lotes = Lote.objects.select_related('curador').all()
    data = []
    for l in lotes:
        data.append({
            'id': l.id,
            'codigo_catalogo': l.codigo_catalogo,
            'titulo_obra': l.titulo_obra,
            'autor_epoca': l.autor_epoca,
            'precio_base': f"${l.precio_base}",
            'curador': f"{l.curador.apellido} {l.curador.nombre}",
        })
    return JsonResponse({'data': data})

def guardarLote(request):
    codigo_catalogo = request.POST["codigo_catalogo"]
    titulo_obra = request.POST["titulo_obra"]
    autor_epoca = request.POST["autor_epoca"]
    precio_base = request.POST["precio_base"]
    descripcion = request.POST["descripcion"]
    id_curador = request.POST["curador"]

    curadorSeleccionado = Curador.objects.get(id=id_curador)
    Lote.objects.create(
        codigo_catalogo=codigo_catalogo,
        titulo_obra=titulo_obra,
        autor_epoca=autor_epoca,
        precio_base=precio_base,
        descripcion=descripcion,
        curador=curadorSeleccionado
    )
    messages.success(request, "Lote registrado exitosamente")
    return redirect('/')

def editarLote(request, id):
    lote = Lote.objects.get(id=id)
    curadoresBdd = Curador.objects.all()
    return render(request, 'lotes/editarLote.html', {'loteEditar': lote, 'curadores': curadoresBdd})

def procesarEdicionLote(request):
    lote = Lote.objects.get(id=request.POST["id"])
    lote.codigo_catalogo = request.POST["codigo_catalogo"]
    lote.titulo_obra = request.POST["titulo_obra"]
    lote.autor_epoca = request.POST["autor_epoca"]
    lote.precio_base = request.POST["precio_base"]
    lote.descripcion = request.POST["descripcion"]
    lote.curador = Curador.objects.get(id=request.POST["curador"])
    lote.save()
    messages.success(request, "Lote actualizado exitosamente")
    return redirect('/')

def eliminarLote(request, id):
    Lote.objects.get(id=id).delete()
    messages.success(request, "Lote eliminado exitosamente")
    return redirect('/')


def listadoCuradores(request):
    return render(request, "curadores/listadoCuradores.html")

def apiCuradores(request):
    curadores = Curador.objects.all()
    data = []
    for c in curadores:
        data.append({
            'id': c.id,
            'cedula': c.cedula,
            'nombre_completo': f"{c.apellido} {c.nombre}",
            'especialidad': c.especialidad,
            'correo': c.correo,
        })
    return JsonResponse({'data': data})

def guardarCurador(request):
    Curador.objects.create(
        cedula=request.POST["cedula"],
        apellido=request.POST["apellido"],
        nombre=request.POST["nombre"],
        especialidad=request.POST["especialidad"],
        correo=request.POST["correo"]
    )
    messages.success(request, "Curador guardado exitosamente")
    return redirect('/curadores/')

def editarCurador(request, id):
    curador = Curador.objects.get(id=id)
    return render(request, 'curadores/editarCurador.html', {'curadorEditar': curador})

def procesarEdicionCurador(request):
    curador = Curador.objects.get(id=request.POST["id"])
    curador.cedula = request.POST["cedula"]
    curador.apellido = request.POST["apellido"]
    curador.nombre = request.POST["nombre"]
    curador.especialidad = request.POST["especialidad"]
    curador.correo = request.POST["correo"]
    curador.save()
    messages.success(request, "Curador actualizado exitosamente")
    return redirect('/curadores/')

def eliminarCurador(request, id):
    Curador.objects.get(id=id).delete()
    messages.success(request, "Curador eliminado exitosamente")
    return redirect('/curadores/')


def listadoColeccionistas(request):
    return render(request, "coleccionistas/listadoColeccionistas.html")

def apiColeccionistas(request):
    coleccionistas = Coleccionista.objects.all()
    data = []
    for col in coleccionistas:
        data.append({
            'id': col.id,
            'cedula': col.cedula,
            'nombre_completo': f"{col.apellido} {col.nombre}",
            'telefono': col.telefono,
            'correo': col.correo,
        })
    return JsonResponse({'data': data})

def guardarColeccionista(request):
    Coleccionista.objects.create(
        cedula=request.POST["cedula"],
        apellido=request.POST["apellido"],
        nombre=request.POST["nombre"],
        telefono=request.POST["telefono"],
        correo=request.POST["correo"]
    )
    messages.success(request, "Coleccionista guardado exitosamente")
    return redirect('/coleccionistas/')

def editarColeccionista(request, id):
    coleccionista = Coleccionista.objects.get(id=id)
    return render(request, 'coleccionistas/editarColeccionista.html', {'coleccionistaEditar': coleccionista})

def procesarEdicionColeccionista(request):
    coleccionista = Coleccionista.objects.get(id=request.POST["id"])
    coleccionista.cedula = request.POST["cedula"]
    coleccionista.apellido = request.POST["apellido"]
    coleccionista.nombre = request.POST["nombre"]
    coleccionista.telefono = request.POST["telefono"]
    coleccionista.correo = request.POST["correo"]
    coleccionista.save()
    messages.success(request, "Coleccionista actualizado exitosamente")
    return redirect('/coleccionistas/')

def eliminarColeccionista(request, id):
    Coleccionista.objects.get(id=id).delete()
    messages.success(request, "Coleccionista eliminado exitosamente")
    return redirect('/coleccionistas/')


def listadoPujas(request):
    lotesBdd = Lote.objects.all()
    coleccionistasBdd = Coleccionista.objects.all()
    return render(request, "pujas/listadoPujas.html", {
        'lotes': lotesBdd,
        'coleccionistas': coleccionistasBdd
    })

def apiPujas(request):
    pujas = Puja.objects.select_related('lote', 'coleccionista').all()
    data = []
    for p in pujas:
        data.append({
            'id': p.id,
            'lote': f"{p.lote.codigo_catalogo} - {p.lote.titulo_obra}",
            'coleccionista': f"{p.coleccionista.apellido} {p.coleccionista.nombre}",
            'monto_ofertado': f"${p.monto_ofertado}",
            'fecha_puja': p.fecha_puja.strftime("%d/%m/%Y %H:%M") if hasattr(p, 'fecha_puja') and p.fecha_puja else '',
        })
    return JsonResponse({'data': data})

def guardarPuja(request):
    loteSel = Lote.objects.get(id=request.POST["lote"])
    coleccionistaSel = Coleccionista.objects.get(id=request.POST["coleccionista"])
    Puja.objects.create(
        lote=loteSel,
        coleccionista=coleccionistaSel,
        monto_ofertado=request.POST["monto_ofertado"]
    )
    messages.success(request, "Puja registrada exitosamente")
    return redirect('/pujas/')

def editarPuja(request, id):
    puja = Puja.objects.get(id=id)
    lotesBdd = Lote.objects.all()
    coleccionistasBdd = Coleccionista.objects.all()
    return render(request, 'pujas/editarPuja.html', {
        'pujaEditar': puja,
        'lotes': lotesBdd,
        'coleccionistas': coleccionistasBdd
    })

def procesarEdicionPuja(request):
    puja = Puja.objects.get(id=request.POST["id"])
    puja.lote = Lote.objects.get(id=request.POST["lote"])
    puja.coleccionista = Coleccionista.objects.get(id=request.POST["coleccionista"])
    puja.monto_ofertado = request.POST["monto_ofertado"]
    puja.save()
    messages.success(request, "Puja actualizada exitosamente")
    return redirect('/pujas/')

def eliminarPuja(request, id):
    Puja.objects.get(id=id).delete()
    messages.success(request, "Puja eliminada exitosamente")
    return redirect('/pujas/')