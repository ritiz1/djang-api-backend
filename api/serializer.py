from rest_framework import serializers
from .models import Items

class ItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = Items
        fields = '__all__'
        app_label = 'api'
        # fields = ['id', 'user', 'name', 'category', 'price', 'created_at']
# THis is a ModelSerializer. It is the laziest and best way to write code. 
# model= item : refers to the model we created in models.py
# fields= '__all__' : we want to include all the fields of and convert those to json. 


# Serializer is basically a translator that translets the model code to the json format. 
