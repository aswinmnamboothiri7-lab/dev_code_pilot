from django.urls import path
from answer.views import AnswerCreateView,AnswerListView,AnswerUpdateView

urlpatterns=[
    path("submission/<int:pk>/solution/",AnswerCreateView.as_view()),
    path("submission/<int:pk>/solution/<int:pk>/",AnswerListView.as_view()),
    
]