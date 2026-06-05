from django.forms import ModelForm
from .models import Furniture



class FurnitureForm(ModelForm):
    class Meta:
        model = Furniture
        fields = '__all__'