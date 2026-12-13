import json
from django.shortcuts import render
from .models import Product
from django.http.response import JsonResponse,HttpResponse
from django.views.decorators.http import require_GET,require_http_methods, require_POST 
from django.views.decorators.csrf import csrf_exempt
from django.http import Http404,HttpRequest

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
@csrf_exempt
@require_http_methods(["GET","POST"])
def product_list(request: HttpRequest):

    if request.method == "POST":
        body= json.loads(request.body)

        last_item= temp_data[-1]

        new_product={
            "id":last_item["id"]+1,
            "name":body["name"],
            "price":body["price"],
            "stock":body["stock"]
        }
    temp_data.append(new_product)

    return JsonResponse({
        "message":"Product added successfully",
        "status":201
    })

    
    
    # max_price=request.GET.get("max_price")
    # if max_price:
    #     for pr in temp_data :
    #         if pr ["price"]>float(max_price):
    #             data.remove(pr)

    # return render(
    #     request,
    #     "products/products_list.html",
    #     {"products":data},
    # )

def products_detail(request,pk):
    data={}

    for i in temp_data:
        if i["id"]==pk:
            data= i
            break

    if not data:
        # # print("")
        # return redirect("products:list")
        raise Http404(f"Producst with {pk} is dose not exist.")
    
    return render(
        request,
        "products/products_detail.html",
        {
            "data":data
        },  
    )

def product_json(request,pk:int):
    data={}

    for i in temp_data:
        if i["id"]==pk:
            data=i
            break
    
    if not data :
        return JsonResponse(
            {
            "error":f"Products with id :'{pk}'does not exist",
            "status_code": 404,
        })
    
    return JsonResponse({
        "id":data["id"],
        "name":data["name"],
        "price":data["price"],                
        "stock":data["stock"],
    })

@require_GET
def search_products(request:HttpRequest):
    query = request.GET.get("q")

    if not query:
        raise Http404("please providea query")

    try:
        q=query.strip()
        data=next((x for x in temp_data if x["name"].casefold()==q.casefold()))
    except Exception:
        raise Http404(f"{id} does not exist")
    return render(
        request,
        "products/products_list.html",
        {"products":data},
    )


    # data={}

    # search=request.GET.get("search")

    # for search in temp_data :
    #     if  data['name'] == search :
    #         data = search            
    #         break

    # return render(
    #     request,
    #     "products/products_list.html",
    #     {"products":data},
    # )