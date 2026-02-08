from rest_framework import serializers
from appointmentmanagement.models import Appointment
from django.contrib.auth.models import User


class AppointmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Appointment
        fields = "__all__"
        read_only_fields = [
            'id',
            'owner',
            'created_date',
            'updated_date',
        ]
class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User
        fields = ["id","username","email","password"]
        

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)