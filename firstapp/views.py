from django.shortcuts import render,redirect
from .import forms
from .models import relation
# Create your views here.
def first_view(request):
    if request.method=='POST':
        form=forms.relation_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/home/')
    else:
        form=forms.relation_form()
    return render(request,'home.html',{'form':form})
