
from django.urls import path
import blog.views as views

urlpatterns = [
    path('', views.home, name='home'),  # Fixed: added 'views.' prefix
    path('news/detail/<int:news_id>/', views.news_detail_view, name='news_detail'),
    path("news/category/<int:category_id>", views.news_category_list)
]