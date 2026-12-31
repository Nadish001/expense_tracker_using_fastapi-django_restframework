
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from app import views
router = DefaultRouter()
router.register("expenses", views.ExpenseViewSet, basename="expense")

urlpatterns = [
    path("register/", views.RegisterView.as_view()),
    path("login/", views.LoginView.as_view()),
    path("", include(router.urls)),
]