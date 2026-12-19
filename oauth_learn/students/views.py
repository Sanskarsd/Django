from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Student
from .serializers import StudentSerializer
from oauth2_provider.contrib.rest_framework import TokenHasReadWriteScope


class StudentListView(APIView):

    permission_classes = [TokenHasReadWriteScope]

    def get(self, request):

        students = Student.objects.all()

        serializer = StudentSerializer(students, many=True)

        return Response(serializer.data)