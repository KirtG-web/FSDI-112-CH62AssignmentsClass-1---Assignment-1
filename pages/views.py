from django.views.generic import TemplateView

# Home page view
class HomePageView(TemplateView):
    template_name = "pages/home.html"

# About page view
class AboutPageView(TemplateView):
    template_name = "pages/about.html"

