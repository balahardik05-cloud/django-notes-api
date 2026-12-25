from django.urls import path,include
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from .views import NoteViewSet
router=DefaultRouter()
router.register("notes",NoteViewSet,basename="note")
urlpatterns=[path("",include(router.urls)),path("auth/token/",obtain_auth_token,name="api-token")]
