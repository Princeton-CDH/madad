"""
URL configuration for madad project.
"""
from django.contrib import admin
from django.conf.urls.i18n import i18n_patterns
from django.urls import include, path

from madad.views import home

# configure admin site
admin.site.site_header = "Madad Admin"          # Main header at the top of pages

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),

]

# urls that should be available in multiple languages
urlpatterns += i18n_patterns(
    path("", include("geniza.common.urls", namespace="common")),
    path("", include("geniza.corpus.urls", namespace="corpus")),
)
