from django.http import HttpResponse
from django.contrib.auth import authenticate, login
from django.middleware.csrf import get_token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Product
from .Serializer import ProductSerializer
from rest_framework import status 
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly
from rest_framework import viewsets
 
class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

 
 
 
 
 
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )

        if user:
            login(request, user)
            return HttpResponse('Logged in')
        else:
            return HttpResponse('Invalid credentials')

    csrf_token = get_token(request)

    return HttpResponse(f"""
        <html>
        <body>
            <h2>Login</h2>

            <form method="post">
                <input type='hidden' name='csrfmiddlewaretoken' value='{csrf_token}'>

                <input type="text" name='username' placeholder='Username'><br><br>

                <input type="password" name='password' placeholder='Password'><br><br>

                <button type='submit'>Login</button>
            </form>

        </body>
        </html>
    """)
 
 
 
 
 
 
 
 
 
 
 

# @api_view(['GET'])
# def product_list(request):
#     products = Product.objects.all()
#     serializer = ProductSerializer(products, many=True)
#     return Response(serializer.data)



# @api_view(['POST']) 
# @permission_classes([IsAuthenticated])
# def create_product(request):  
#     serializer = ProductSerializer(data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=201)
#     return Response(serializer.errors, status=400)

# @api_view(['PUT'])
# @permission_classes([IsAuthenticated])
# def update_product(request, pk):  
#     try:
#         product = Product.objects.get(pk=pk)
#     except Product.DoesNotExist:
#         return Response(status=404)

#     serializer = ProductSerializer(product, data=request.data)
#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data)
#     return Response(serializer.errors, status=400)


# @api_view(["DELETE"])
# @permission_classes([IsAuthenticated])
# def delete_product(request, pk):
#     try:
#         product = Product.objects.get(pk=pk)
#     except Product.DoesNotExist:
#         return Response(
#             {"detail": "Product not found"},
#             status=status.HTTP_404_NOT_FOUND,
#         )

#     product.delete()
#     return Response(status=status.HTTP_204_NO_CONTENT)


# def login_view(request):
#     if request.method == 'POST':
#         user = authenticate(
#             request, username=request.POST['username'], 
#             password=request.POST['password']
#         )
        
#         if user:
#             login(request, user)
#             return HttpResponse("logged in")
#         else:
#             return HttpResponse("invalid credentials")

