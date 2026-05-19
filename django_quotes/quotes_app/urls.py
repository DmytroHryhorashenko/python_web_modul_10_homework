from django.urls import path

from . import views

urlpatterns = [
    path("", views.quote_list, name="quote_list"),
    path("tag/<slug:slug>/", views.quote_by_tag, name="quote_by_tag"),
    path("authors/", views.author_list, name="author_list"),
    path("author/<slug:slug>/", views.author_detail, name="author_detail"),
    path("register/", views.register, name="register"),
    path("login/", views.UserLoginView.as_view(), name="login"),
    path("logout/", views.UserLogoutView.as_view(), name="logout"),
    path("quotes/add/", views.quote_add, name="quote_add"),
    path("authors/add/", views.author_add, name="author_add"),
    path("scrape/", views.scrape_quotes, name="scrape_quotes"),
]
