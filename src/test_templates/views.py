from datetime import datetime
from django.contrib import messages
from django.shortcuts import render

# Create your views here.

def test_view(request):
    mi_lista = [
    "Multímetro digital",
    "Osciloscopio",
    "Fuente de alimentación regulada",
    "Generador de funciones",
    "Cautín eléctrico",
    "Estación de soldadura de aire caliente",
    "Pinza amperimétrica",
    "Analizador de energía",
    "Variador de frecuencia (VFD)",
    "Contactor electromagnético",
    "Relé térmico de sobrecarga",
    "Transformador de aislamiento",
    "Interruptor magnetotérmico",
    "PLC (Controlador Lógico Programable)",
    "Motor eléctrico trifásico",
    "Servomotor industrial",
    "Pirómetro infrarrojo",
    "Cargador de baterías industrial",
    "Sistema de Alimentación Ininterrumpida (UPS)",
    "Lámpara estroboscópica"
]
    context = {
        "title": "TEST TEMPLATES",
        "my_number":1234,
        "my_number2":2000,
        "today": datetime.now().today(),
        "my_list": mi_lista
    }
    template = "test_templates/detail_view.html"
    messages.add_message(request, messages.INFO, 'mensaje de prueba1')
    messages.add_message(request, messages.INFO, 'mensaje de prueba2')
    return render (request, template, context)

