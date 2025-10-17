
from django.contrib import admin
from django.urls import path
from tags import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('v1/tag/', views.SoftwareListCreate.as_view()),
    path("v1/tag/<str:pk>/", views.SoftwareRetrievUpdateDestroy.as_view()),
]
