from django.http import JsonResponse
from django.shortcuts import render
from rest_framework.views import APIView
from .models import student
from .serialiser import studentSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.views import View
from django.http import HttpResponse


class MyView(APIView): 
        def get(self, request):
            x=student.objects.all()
            y=studentSerializer(x, many=True)
            return Response(y.data)
        def post(self, request):
            a=studentSerializer(data=request.data)
            if a.is_valid():
                a.save()
                return Response(a.data)
            return Response(a.errors)
        def put(self, request, pk):
            x=student.objects.get(pk=pk)
            a=studentSerializer(x, data=request.data)
            if a.is_valid():
                a.save()
                return Response(a.data)
            return Response(a.errors)
        def patch(self, request, pk):
            x=student.objects.get(pk=pk)
            a=studentSerializer(x, data=request.data, partial=True)
            if a.is_valid():
                a.save()
                return Response(a.data)
            return Response(a.errors)
        def delete(self, request, pk):
            x=student.objects.get(pk=pk)
            x.delete()
            return Response("Student deleted successfully")
