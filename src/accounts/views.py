from django.contrib import messages
from django.shortcuts import render, redirect


from forms.form import NewUserEmailForm

# Create your views here.

def createAccount(request):
    if request.method == "POST":
        form = NewUserEmailForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully.")
            return redirect("/analytics/sales/")
        else:
            return render(request, "accounts/create.html", {
                "form": form,})
    else:
        form = NewUserEmailForm()

        return render(request, "accounts/create.html", {
            "form": form,
            })


