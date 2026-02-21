from django.urls import re_path
from .consumers import DeploymentConsumer

websocket_urlpatterns = [
    re_path(r"ws/deploy/$", DeploymentConsumer.as_asgi()),
]