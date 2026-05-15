from django.shortcuts import render
from .models import Products, Comments

def products_list(request):
    product_list = Products.objects.all()
    context = {
        'products': product_list
    }

    return render(request, template_name= 'comment_project/products_list.html',context=context)

def form_review(requst):
    pass