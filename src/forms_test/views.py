from django.shortcuts import render

# Create your views here.
from .forms import product_form

def home(request):

    form = product_form(request.POST or None)
    context = {
        "form": form
    }
    template = "forms_test/home.html"

    if form.is_valid():
        form.user = request.user
        print(form.cleaned_data)
        form.save()
    return render(request, template, context)