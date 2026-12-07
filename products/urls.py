from django.urls import path
from . import views  


urlpatterns=[
    # http://localhost:8000/products/
    path("",views.product_list,name="products_list"),
    path("<int:pk>/",views.products_detail,name="products_detail")
    
]