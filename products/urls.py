from django.urls import path
from .views import product_list 


urlpatterns=[
    path("",product_list,name="products_list"),
    # path=("<int:id>",products_details,name="products_details")
]