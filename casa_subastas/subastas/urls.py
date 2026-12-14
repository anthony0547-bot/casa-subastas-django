from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('api/lotes/', views.apiLotes, name='apiLotes'),
    path('guardarLote/', views.guardarLote),
    path('editarLote/<id>', views.editarLote),
    path('procesarEdicionLote/', views.procesarEdicionLote),
    path('eliminarLote/<id>', views.eliminarLote),

    path('curadores/', views.listadoCuradores),
    path('api/curadores/', views.apiCuradores, name='apiCuradores'),
    path('guardarCurador/', views.guardarCurador),
    path('editarCurador/<id>', views.editarCurador),
    path('procesarEdicionCurador/', views.procesarEdicionCurador),
    path('eliminarCurador/<id>', views.eliminarCurador),

    path('coleccionistas/', views.listadoColeccionistas),
    path('api/coleccionistas/', views.apiColeccionistas, name='apiColeccionistas'),
    path('guardarColeccionista/', views.guardarColeccionista),
    path('editarColeccionista/<id>', views.editarColeccionista),
    path('procesarEdicionColeccionista/', views.procesarEdicionColeccionista),
    path('eliminarColeccionista/<id>', views.eliminarColeccionista),

    path('pujas/', views.listadoPujas),
    path('api/pujas/', views.apiPujas, name='apiPujas'),
    path('guardarPuja/', views.guardarPuja),
    path('editarPuja/<id>', views.editarPuja),
    path('procesarEdicionPuja/', views.procesarEdicionPuja),
    path('eliminarPuja/<id>', views.eliminarPuja),
]