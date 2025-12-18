from django.urls import path
from pages.views import AboutView, RulesView  # Импортируем CBV

app_name = 'pages'

urlpatterns = [
    path('about/', AboutView.as_view(), name='about'),
    path('rules/', RulesView.as_view(), name='rules'),
]
