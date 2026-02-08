from django.shortcuts import render

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
from appointmentmanagement.serializers import UserSerializer,AppointmentSerializer
from rest_framework import authentication,permissions,serializers
from appointmentmanagement.models import User,Appointment
class SignUpView(CreateAPIView):

    serializer_class=UserSerializer

class AppointmentCreateListView(CreateAPIView,ListAPIView):

    serializer_class = AppointmentSerializer

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


    def get_queryset(self):
        return Appointment.objects.filter(owner=self.request.user)
    
class AppointmentRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.BasicAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    serializer_class = AppointmentSerializer

    def get_object(self):
        
        event_obj = Appointment.objects.get(id=self.kwargs.get("pk"))

        if event_obj.owner != self.request.user:
            raise serializers.ValidationError("You do not have permission to access this event.")

        return event_obj
    
