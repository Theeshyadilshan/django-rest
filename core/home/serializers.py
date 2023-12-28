from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, data):
        if data['username']:
            if User.objects.filter(username=data['username']).exists():
                raise serializers.ValidationError('user name has taken')
        if data['email']:
            if User.objects.filter(email=data['email']).exists():
                raise serializers.ValidationError('email name has taken')
        return data

    def create(self, validated_data):
        user = User.objects.create(username=validated_data['username'], email=validated_data['email'])
        user.set_password(validated_data['password'])
        user.save()
        return validated_data


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()


class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Color
        fields = ['color_name']


class PersonSerializer(serializers.ModelSerializer):
    # color=ColorSerializer()
    country = serializers.SerializerMethodField()
    color_value = serializers.SerializerMethodField()

    class Meta:
        model = Person
        fields = '__all__'
        # depth=1

    def get_country(self, instance):
        return 'sri lanka'

    def get_color_value(self, instance):
        if instance.color and instance.color.id is not None:
            color_obj = Color.objects.get(id=instance.color.id)
            return color_obj.color_name
        return None

    def validate(self, data):
        if data['age'] < 18:
            raise serializers.ValidationError('age should be greater than 18')
        return data

    # def validate_age(self, age):
    #     if age<18:
    #         raise serializers.ValidationError('age should be greater than 18')
    #     return age
