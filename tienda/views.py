from django.shortcuts import render, redirect, get_object_or_404
from .models import Juguete
from .forms import JugueteForm

def catalogo(request):
    juguetes = Juguete.objects.all()
    categoria_actual = request.GET.get('categoria', '')
    busqueda_actual = request.GET.get('q', '')

    if categoria_actual:
        juguetes = juguetes.filter(categoria=categoria_actual)
    if busqueda_actual:
        juguetes = juguetes.filter(nombre__icontains=busqueda_actual)

    return render(request, 'tienda/catalogo.html', {
        'juguetes': juguetes,
        'categoria_actual': categoria_actual,
        'busqueda_actual': busqueda_actual
    })

def agregar_juguete(request):
    if request.method == 'POST':
        form = JugueteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('catalogo')
    else:
        form = JugueteForm()
    return render(request, 'tienda/agregar_juguete.html', {'form': form, 'editando': False})

def editar_juguete(request, id):
    juguete = get_object_or_404(Juguete, id=id)
    if request.method == 'POST':
        form = JugueteForm(request.POST, request.FILES, instance=juguete)
        if form.is_valid():
            form.save()
            return redirect('catalogo')
    else:
        form = JugueteForm(instance=juguete)
    return render(request, 'tienda/agregar_juguete.html', {
        'form': form,
        'editando': True,
        'juguete': juguete
    })

def eliminar_juguete(request, id):
    juguete = get_object_or_404(Juguete, id=id)
    if request.method == 'POST':
        juguete.delete()
    return redirect('catalogo')