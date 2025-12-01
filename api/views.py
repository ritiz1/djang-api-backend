from django.shortcuts import render, get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Items
from .serializer import ItemSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerOrReadOnly

class ItemList(APIView):

    permission_classes = [IsAuthenticated,IsOwnerOrReadOnly]

    def get(self,request):

        # start with everything
        items= Items.objects.all()


        #.Apply filters ()
        category = request.query_params.get('category')
        max_price = request.query_params.get('max_price')
        min_price = request.query_params.get('min_price')

        #Search tells django to search what is after? if that is category than goes to category.
        search = request.query_params.get('search')

        if category:
            items = items.filter(category=category)
        if max_price:
            items = items.filter(price__lte = max_price)
        if min_price:
            items = items.filter(price__gte = min_price)

        #now to convert that in the json format. 
        if search:
            items = items.filter(name__icontains = search)

        serializer= ItemSerializer(items, many=True)
        return Response(serializer.data)

    
    def post(self,request):
        
        serializer= ItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data)
        return Response(serializer.errors,status=400)

    

# this is class 2 now: THE INDIVIDUAL (Retrieve Update , Destroy)
class ItemDetail(APIView):
    def get_object(self,pk):
        return get_object_or_404(Items,pk=pk)
    
    def get(self,request,pk):
        item= self.get_object(pk)
        serializer = ItemSerializer(item)
        return Response(serializer.data)
         
    def put(self, request,pk):
        item= self.get_object(pk)
        serializer=ItemSerializer(item,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=400)

    def patch(self,request,pk):
        item = self.get_object(pk)
        serializer=ItemSerializer(item,data=request.data, partial= True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=400)

    def delete(self,request,pk):
        item = self.get_object(pk)
        item.delete()
        return Response({'message': 'Item deleted successfully'},status=204)
        


