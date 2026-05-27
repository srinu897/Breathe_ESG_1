from django.contrib.auth.models import User

from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import (
    UserSerializer,
    RegisterSerializer
)


class UserListView(
    generics.ListAPIView
):

    queryset = User.objects.all()

    serializer_class = UserSerializer


class RegisterView(
    generics.CreateAPIView
):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer


class UserDetailView(
    APIView
):

    def get(
        self,
        request,
        pk
    ):

        try:

            user = User.objects.get(
                pk=pk
            )

        except User.DoesNotExist:

            return Response(
                {
                    "error":
                    "User not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = UserSerializer(
            user
        )

        return Response(
            serializer.data
        )