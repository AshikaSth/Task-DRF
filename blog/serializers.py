from .models import *
from rest_framework import serializers



class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields= '__all__'


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields= '__all__'        


class PostSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id= serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source ='category',
        write_only=True
    )
    author = AuthorSerializer(read_only=True)
    author_id=  serializers.PrimaryKeyRelatedField(
        queryset=Author.objects.all(),
        source ='author',
        write_only=True
    )

    class Meta:
        model = Post
        fields= '__all__'