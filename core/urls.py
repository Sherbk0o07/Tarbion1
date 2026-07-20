from django.urls import path
import core.views as v


urlpatterns = [
    path('',v.HomeView.as_view(),name='home-view'),
    path('blog/',v.BlogView.as_view(),name='blog-view'),
    path('contact/',v.ContactView.as_view(),name='contact-view'),
    path('category/<int:pk>/',v.NewsDetailView.as_view(),name='news-detail'),
    path('teacher/<int:pk>/',v.TeacherDetailView.as_view(),name="teacher-detail"),
]