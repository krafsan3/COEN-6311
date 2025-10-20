from django.contrib import admin
from django.urls import path
from marketplace import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Public pages
    path('', views.home, name='home'),
    path('browse/', views.browse_all, name='browse_all'),
    path('search/', views.search_redirect, name='search_redirect'),
    path('textbooks/<str:course_code>/', views.textbook_list, name='textbook_list'),

    # Auth
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # HAVE
    path('have/add/', views.add_textbook_view, name='add_textbook'),
    path('have/', views.my_textbooks_view, name='my_textbooks'),
    path('have/<int:pk>/delete/', views.delete_textbook_confirm, name='delete_textbook_confirm'),
    path('have/<int:pk>/delete/confirm/', views.delete_textbook_view, name='delete_textbook'),

    # NEED
    path('need/add/', views.need_add_view, name='need_add'),
    path('need/', views.my_needs_view, name='my_needs'),

    # Trade view
    path('trade/<str:course_code>/', views.trade_list, name='trade_list'),
]
