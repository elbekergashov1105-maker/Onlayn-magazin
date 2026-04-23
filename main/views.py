from django.shortcuts import render, redirect, get_object_or_404
from .models import Tovar, Category

 
def home(request):
    return render(request, "home.html")

def tovar(request):
    tovars = Tovar.objects.all().order_by('-created_at')
    return render(request, 'tovar.html', {'tovars': tovars})

def tovar_detail(request, tovar_id):
    tovar = get_object_or_404(Tovar, id=tovar_id)
    return render(request, 'tovar_detail.html', {'tovar': tovar})

def tovar_create(request):
    if request.method == 'POST':
        category_id = request.POST.get('category')
        category = get_object_or_404(Category, id=category_id)
        nomi = request.POST.get('nomi')
        content = request.POST.get('content')
        author = request.POST.get('author')
        narxi = request.POST.get('narxi')
        rasm = request.FILES.get('rasm')
        if nomi and content and author and narxi:
            Tovar.objects.create(category=category, nomi=nomi, content=content, author=author, narxi=narxi, rasm=rasm)
            return redirect('tovar')
    categories = Category.objects.all()
    return render(request, 'tovar_create.html', {'categories': categories })

def tovar_update(request, tovar_id):
    tovar = get_object_or_404(Tovar, id=tovar_id)
    if request.method == 'POST':
        category_id = request.POST.get('category')
        category = get_object_or_404(Category, id=category_id)
        nomi = request.POST.get('nomi')
        content = request.POST.get('content')
        author = request.POST.get('author')
        narxi = request.POST.get('narxi')
        rasm = request.FILES.get('rasm')
        if nomi and content and author and narxi:
            tovar.category = category
            tovar.nomi = nomi
            tovar.content = content
            tovar.author = author
            tovar.narxi = narxi
            tovar.rasm = rasm
            tovar.save()
            return redirect('tovar_detail', tovar_id=tovar_id)
    categories = Category.objects.all()
    return render(request, 'tovar_update.html', {'tovar': tovar, 'categories': categories })

def tovar_delete(request, tovar_id):
    tovar = get_object_or_404(Tovar, id=tovar_id)
    if request.method == "POST":
        tovar.delete()
        return redirect('tovar')
    return render(request, 'tovar_delete.html', {'tovar': tovar})

    