from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Departamento, Objeto
from .forms import DepartamentoForm, ObjetoForm


def listar_crear_departamentos(request):
    if request.method == "POST":
        form = DepartamentoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = DepartamentoForm()

    departamentos = Departamento.objects.all().order_by('-id')
    
    context = {
        "departamentos": departamentos,
        "form": form
    }
    return render(request, 'sistema_inventario/index.html', context)

def obtener_departamento(request, pk):
    departamento = get_object_or_404(Departamento, pk=pk)
    if request.method == "POST":
        form = ObjetoForm(request.POST)
        if form.is_valid():
            nuevo_objeto = form.save(commit=False)
            nuevo_objeto.departamento = departamento
            nuevo_objeto.save()
            return redirect(request.path)
    else:
        form = ObjetoForm()

    context = {
        "departamento": departamento,
        "form": form,
    }
    return render(request, 'sistema_inventario/departamento.html', context)

def editar_apartamento(request, pk):
    departamento = get_object_or_404(Departamento, pk=pk)

    if request.method == 'POST':
        form = DepartamentoForm(request.POST, instance=departamento)
        if form.is_valid():
            form.save()
            return redirect("departamento", pk=pk)
    else:
        form = DepartamentoForm(instance=departamento)
    context = {
        'departamento': departamento,
        'form': form
    }
    return render(request, 'sistema_inventario/editar_departamento.html', context)

def eliminar_departamento(request, pk):
    departamento = get_object_or_404(Departamento, pk=pk)
    if request.method == 'POST':
        departamento.delete()
        return redirect("index")
    context = {
        "departamento": departamento
    }
    return render(request, 'sistema_inventario/eliminar_departamento.html', context)

def eliminar_objeto(request, pk):
    objeto = get_object_or_404(Objeto, pk=pk)
    departamento_pk = objeto.departamento.pk
    if request.method == "POST":
        objeto.delete()
        return redirect("departamento", pk=departamento_pk)
    context = {
        "objeto": objeto,
        "departamento": departamento_pk
    }
    return render(request, 'sistema_inventario/eliminar_objeto.html', context)