from django.shortcuts import render, get_object_or_404, redirect
from .models import Products, Comments

def products_list(request):
    product_list = Products.objects.all()
    context = {
        'products': product_list
    }

    return render(request, template_name= 'comment_project/products_list.html',context=context)

def comments_list(request, id):
    product = get_object_or_404(Products, id=id)
    comments_list = Comments.objects.filter(product_id = id)
    context = {
        'comments': comments_list,
        'product': product
    }

    return render(request, template_name='comment_project/comments_list.html', context=context)

def form_review(request, id):
    product = get_object_or_404(Products, id=id)

    if request.method == "POST":
        Comments.objects.create( 
            product = product,
            author_name = request.POST.get('author_name'),
            comment_text = request.POST.get('comment_text'),
            rating = request.POST.get('rating')
            )
        return redirect('product_details', id=id)

    return render(request, template_name='comment_project/form.review.html', context = {'product': product}) 
def details(request, id):
    product = get_object_or_404(Products, id=id)
    context = {
        "product": product
    }

    return render(request, template_name='comment_project/details.html', context=context)