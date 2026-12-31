

from django.contrib.auth import authenticate
from rest_framework import generics, permissions, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
import re
from app.models import *
from app.serializers import*


class RegisterView(generics.CreateAPIView):

    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]  # no login needed here


class LoginView(generics.GenericAPIView):

    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = authenticate(request, **serializer.validated_data)
        if user is None:
            raise ValidationError({"detail": "Wrong username or password"})

        token, created = Token.objects.get_or_create(user=user)
        return Response({"user_id": user.id, "token": token.key})


class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer
    def get_queryset(self):
        expenses = Expense.objects.filter(user=self.request.user)
        category = self.request.query_params.get("category")
        if category:
            expenses = expenses.filter(category=category)
        month = self.request.query_params.get("month")
        if month:
            if not re.fullmatch(r"[1-9]\d{3}-(0[1-9]|1[0-2])", month):
                raise ValidationError({"month": "Use YYYY-MM, like 2026-12"})
            year, number = month.split("-")
            expenses = expenses.filter(date__year=year, date__month=number)
        return expenses
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)