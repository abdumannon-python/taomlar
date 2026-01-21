from unicodedata import category

from django.shortcuts import render,redirect,get_object_or_404
from django.views import View
# Create your views here.
from .models import Taom

class ListView(View):
    def get(self,request):
        taom=Taom.objects.all()
        return render(request,'index.html',{'taom':taom})
class DetailView(View):
    def get(self,request,pk):
        taom=get_object_or_404(Taom,id=pk)
        return render(request,'detail.html',{"taom":taom})
class CreateView(View):
    def get(self,request):
        return render(request,'create.html')

    def post(self,request):
        name=request.POST.get('name')
        category=request.POST.get('category')
        price=request.POST.get('price')
        description=request.POST.get('desc')
        image=request.FILES.get('image')
        is_available = True if request.POST.get('mavjudmi') == 'on' else False

        taom=Taom.objects.create(
            name=name,
            category=category,
            price=price,
            description=description,
            image=image,
            is_available=is_available
        )
        taom.save()
        return redirect('index')
class UpdateView(View):
    def get(self,request,pk):
        taom=get_object_or_404(Taom,id=pk)
        return render(request,'update.html',{'taom':taom})

    def post(self,request,pk):
        taom = get_object_or_404(Taom, id=pk)
        taom.name = request.POST.get('name')
        taom.category = request.POST.get('category')
        taom.price = request.POST.get('price')
        taom.description = request.POST.get('desc')
        taom.image = request.FILES.get('image')
        taom.is_available = True if request.POST.get('mavjudmi') == 'on' else False
        taom.save()
        return redirect('index')
class DeleteView(View):
    def get(self,request,pk):
        taom = get_object_or_404(Taom, id=pk)
        return render(request, 'delete.html', {'taom': taom})
    def post(self,request,pk):
        taom=get_object_or_404(Taom,id=pk)
        taom.delete()
        return redirect('index')