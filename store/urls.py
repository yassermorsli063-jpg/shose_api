from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, login_view




#urlpatterns = [
#     path('products/', ProductViewSet.as_view({'get': 'list', 'post': 'create'}), name='product-list')
# ]

router = DefaultRouter()
router.register('products', ProductViewSet)

urlpatterns = [
    path('login/', login_view, name='login'),
    *router.urls,
]







