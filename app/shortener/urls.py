"""
URL configuration for shortener project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from links.views import ShortUrlAPIView, RedirectAPIView, CountLinkRedirectAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('create-short-url/', ShortUrlAPIView.as_view(), name='create-short-url'),
    path('redirect/<str:short_code>/', RedirectAPIView.as_view(), name='redirect-url'),
    path('count-link-redirect/<str:short_code>/', CountLinkRedirectAPIView.as_view(), name='count-link-redirect')

]
