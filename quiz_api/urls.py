from django.urls import path 
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.user_profile_view, name='user-profile'),
    path('quizzes/', views.quiz_list_view, name='quiz_list'),
    path('quizzes/<int:quiz_id>/', views.quiz_detail_view, name='quiz-detail'),
    path('quizzes/<int:quiz_id>/submit/', views.submit_quiz_view, name='submit-quiz'),
    path('test/', views.test_endpoint, name='test'),
]