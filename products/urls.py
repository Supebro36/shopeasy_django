from django.urls import path
from . import views  


urlpatterns=[
    # http://localhost:8000/products/
    path("",views.product_list,name="list"),
    path("<int:pk>/",views.products_detail,name="detail"),
    path("api/<int:pk>/",views.product_json,name="json"),
    
]

app_name="products"