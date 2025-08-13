from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.utils.translation import gettext as _
from django.db.models import Q
from .models import Student
from .serializers import StudentSerializer


class StudentListCreateView(generics.ListCreateAPIView):
    """
    API view for listing all students and creating new students.
    Supports both English and Tamil languages.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get_queryset(self):
        """
        Filter students by search query if provided.
        """
        queryset = Student.objects.all()
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(city__icontains=search_query)
            )
        return queryset
    
    def create(self, request, *args, **kwargs):
        """
        Create a new student with proper error handling.
        """
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': _('Student created successfully.'),
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'message': _('Failed to create student.'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    API view for retrieving, updating, and deleting a specific student.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific student.
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            'message': _('Student retrieved successfully.'),
            'data': serializer.data
        })
    
    def update(self, request, *args, **kwargs):
        """
        Update a student with proper error handling.
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': _('Student updated successfully.'),
                'data': serializer.data
            })
        return Response({
            'message': _('Failed to update student.'),
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, *args, **kwargs):
        """
        Delete a student.
        """
        instance = self.get_object()
        instance.delete()
        return Response({
            'message': _('Student deleted successfully.')
        }, status=status.HTTP_204_NO_CONTENT)


class StudentSearchView(APIView):
    """
    API view for advanced student search functionality.
    """
    def get(self, request):
        """
        Search students by various criteria.
        """
        search_query = request.query_params.get('q', '')
        gender = request.query_params.get('gender', '')
        city = request.query_params.get('city', '')
        is_active = request.query_params.get('is_active', '')
        
        queryset = Student.objects.all()
        
        if search_query:
            queryset = queryset.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(email__icontains=search_query)
            )
        
        if gender:
            queryset = queryset.filter(gender=gender)
        
        if city:
            queryset = queryset.filter(city__icontains=city)
        
        if is_active:
            is_active_bool = is_active.lower() == 'true'
            queryset = queryset.filter(is_active=is_active_bool)
        
        serializer = StudentSerializer(queryset, many=True)
        return Response({
            'message': _('Search completed successfully.'),
            'count': queryset.count(),
            'data': serializer.data
        })


class StudentStatsView(APIView):
    """
    API view for getting student statistics.
    """
    def get(self, request):
        """
        Get various statistics about students.
        """
        total_students = Student.objects.count()
        active_students = Student.objects.filter(is_active=True).count()
        male_students = Student.objects.filter(gender='M').count()
        female_students = Student.objects.filter(gender='F').count()
        other_students = Student.objects.filter(gender='O').count()
        
        # Get top cities
        from django.db.models import Count
        top_cities = Student.objects.values('city').annotate(
            count=Count('id')
        ).order_by('-count')[:5]
        
        return Response({
            'message': _('Statistics retrieved successfully.'),
            'data': {
                'total_students': total_students,
                'active_students': active_students,
                'inactive_students': total_students - active_students,
                'gender_distribution': {
                    'male': male_students,
                    'female': female_students,
                    'other': other_students,
                },
                'top_cities': list(top_cities)
            }
        })
