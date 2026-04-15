from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Cliente, Cuenta, Transaccion, Categoria

class CuentaListView(LoginRequiredMixin, ListView):
    model = Cuenta
    template_name = 'gestion/cuenta_list.html'
    context_object_name = 'cuentas'

    def get_queryset(self):
        return Cuenta.objects.filter(cliente__user=self.request.user)

class CuentaDetailView(LoginRequiredMixin, DetailView):
    model = Cuenta
    template_name = 'gestion/cuenta_detail.html'

class CuentaCreateView(LoginRequiredMixin, CreateView):
    model = Cuenta
    fields = ['numero_cuenta', 'saldo', 'moneda']
    template_name = 'gestion/cuenta_form.html'
    success_url = reverse_lazy('cuenta_list')

    def form_valid(self, form):
        # Asegurar que el usuario tiene un perfil de Cliente
        cliente, created = Cliente.objects.get_or_create(user=self.request.user)
        form.instance.cliente = cliente
        return super().form_valid(form)

class CuentaUpdateView(LoginRequiredMixin, UpdateView):
    model = Cuenta
    fields = ['saldo', 'moneda']
    template_name = 'gestion/cuenta_form.html'
    success_url = reverse_lazy('cuenta_list')

class CuentaDeleteView(LoginRequiredMixin, DeleteView):
    model = Cuenta
    template_name = 'gestion/cuenta_confirm_delete.html'
    success_url = reverse_lazy('cuenta_list')

# CRUD para Transacciones
class TransaccionListView(LoginRequiredMixin, ListView):
    model = Transaccion
    template_name = 'gestion/transaccion_list.html'
    context_object_name = 'transacciones'

    def get_queryset(self):
        return Transaccion.objects.filter(cuenta__cliente__user=self.request.user).order_by('-fecha')

class TransaccionCreateView(LoginRequiredMixin, CreateView):
    model = Transaccion
    fields = ['cuenta', 'monto', 'tipo', 'descripcion', 'categorias']
    template_name = 'gestion/transaccion_form.html'
    success_url = reverse_lazy('transaccion_list')

    def get_form(self, *args, **kwargs):
        form = super().get_form(*args, **kwargs)
        # Solo permitir elegir cuentas propias
        form.fields['cuenta'].queryset = Cuenta.objects.filter(cliente__user=self.request.user)
        return form


