from django import forms
from .models import product_model

MY_CHOICES = (
    ("o1", "Option 1"),
    ("o2", "Option 2"),
    ("o3", "Option 3"),
)

class test_form(forms.Form):
    some_text = forms.CharField(initial="Some text", label="Ingresa un texto")
    description = forms.CharField(widget=forms.Textarea(attrs={"rows": 4, "cols": 40}), label="Descripción")
    boolean = forms.BooleanField(initial=True)
    integer = forms.IntegerField()
    email = forms.EmailField()
    opciones = forms.ChoiceField(choices=MY_CHOICES, widget=forms.Select, label="Selecciona una opcion")
    opciones2 = forms.ChoiceField(choices=MY_CHOICES, widget=forms.RadioSelect)
    opciones3 = forms.ChoiceField(choices=MY_CHOICES, widget=forms.CheckboxSelectMultiple)
    fecha = forms.DateField(widget=forms.SelectDateWidget(years=range(2020, 2031)))


    def clean_integer(self, *args, **kwargs):
        integer = self.cleaned_data.get("integer")
        if integer < 0 or integer > 100:
            raise forms.ValidationError("El valor de integer debe estar entre 0 y 100")
        return integer


class product_form(forms.ModelForm):
    class Meta:
        model = product_model
        fields = [
            "title",
            "slug",
            "price"
        ]
        exclude = []

    def clean_title(self, *args, **kwargs):
        title = self.cleaned_data.get("title")
        if len(title) < 10:
            raise forms.ValidationError("El titulo debe tener al menos 10 caracteres")
        return title
    def clean_slug(self, *args, **kwargs):
        slug = self.cleaned_data.get("slug")
        if len(slug) < 10:
            raise forms.ValidationError("El slug debe tener al menos 10 caracteres")
        if " " in slug:
            raise forms.ValidationError("El slug no puede contener espacios")
        return slug
    