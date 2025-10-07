from django.urls import path, include
from greeting import views
from django.views.generic.base import RedirectView

urlpatterns = [
    path('', views.greeting, name='home'),
    path('about-us/', views.aboutUs, name='about-us'),
    path('page/<str:title>/', views.pages, name='page'),
    path('count/<int:num>/', views.count, name='count'),
    path('contactus/', include('contactus.urls')),
    # path('login/', RedirectView.as_view(url='/')),  
    path('products/',include('products.urls')),
    path('pagevisit/',views.pagevisit,name='page_visit'),
    path('signup/',views.signup_page,name='signup'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_view,name='logout'),
    path('productsapi/', include('productsapi.urls')),
    path('filemaker/', include('filemaker.urls')),



]