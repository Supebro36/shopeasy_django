from django.shortcuts import render
from .models import Product
from django.http.response import Http404
from django.urls import reverse

temp_data=[
    {"id":1,"name":"pen","price":23.65,"stock":34},
    {"id":2,"name":"pencil","price":2,"stock":30},
    {"id":3,"name":"bottle","price":235,"stock":3},
    {"id":4,"name":"card","price":23,"stock":23},
    {"id":5,"name":"paper","price":65,"stock":54},
    {"id":6,"name":"tape","price":25,"stock":32},
    {"id":7,"name":"sharpner","price":2,"stock":14},
    {"id":8,"name":"eraser","price":6,"stock":4},
    {"id":9,"name":"ruler","price":5,"stock":42},
]

# Create your views here.

def product_list(request):
    #data=Product.objects.all()

    # context={"Products":data,}
    url= reverse("products_detail",kwargs={"pk":7})
    print(url)

    return render(
        request,
        "products/products_list.html",
        {"products":temp_data}
    )

def products_detail(request,pk):
    data={}

    for i in temp_data:
        if i["id"]==pk:
            data= i
            break

    if not data:
        return Http404(f"Producst with {pk} is dose not exist.")
    
    return render(
        request,
        "products/products_detail.html",
        {
            "data":data
        },  
    )

