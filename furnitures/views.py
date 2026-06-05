from django.shortcuts import render
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import (ListView, CreateView, DetailView, UpdateView, DeleteView)
from .models import Furniture
from .forms import FurnitureForm


class FurnitureList(ListView):
    template_name = 'furniture_list.html'
    context_object_name = 'furnitures'
    paginate_by = 4

    def get_queryset(self):
        q = self.request.GET.get('q')

        if q:
            return Furniture.objects.filter(
                Q(name__icontains=q) |
                Q(material__icontains=q) |
                Q(color__icontains=q)
            ).order_by('-id')

        return Furniture.objects.all().order_by('-id')


class FurnitureCreate(CreateView):
    model = Furniture
    form_class = FurnitureForm
    template_name = 'furniture_create.html'
    success_url = reverse_lazy('furniture-list')


class FurnitureDetail(DetailView):
    model = Furniture
    template_name = 'furniture_detail.html'
    context_object_name = 'furniture'


class FurnitureUpdate(UpdateView):
    model = Furniture
    form_class = FurnitureForm
    template_name = 'furniture_update.html'

    def get_success_url(self):
        return reverse_lazy(
            'furniture-detail',
            kwargs={
                'pk': self.object.pk
            }
        )


class FurnitureDelete(DeleteView):
    model = Furniture
    template_name = 'furniture_delete.html'
    success_url = reverse_lazy('furniture-list')