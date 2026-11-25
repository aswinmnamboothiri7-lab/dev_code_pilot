from django.shortcuts import render,get_object_or_404
from answer.models import  Answer
from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView
from answer.models import Answer
from answer.serializers import AnswerSerializer
from rest_framework import authentication,permissions
from assessments.permissions import AdminOnly
from submissions.models import Submission
# Create your views here.
class AnswerCreateView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[AdminOnly]
    serializer_class=AnswerSerializer
    queryset=Submission.objects.all()

    def perform_create(self, serializer):
        submission_id = self.kwargs.get('pk')
        submission = get_object_or_404(

                        Submission,id=submission_id)

        answer = Answer.objects.create(
             submission=submission,
                         # other required fields
                         )
        serializer.save(submission_id=submission_id)

    


class AnswerListView(ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[AdminOnly]
    queryset=Answer.objects.all()


class AnswerUpdateView(UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[AdminOnly]
    
    serializer_class=AnswerSerializer

    queryset=Answer.objects.all()

    # def get_object(self):
    #     return Answer.objects.get()


