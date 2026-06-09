from django.urls import path
from .views import index, course_students, student_detail,course_create,student_create,course_update,student_update,course_delete

urlpatterns = [
    path('', index, name='index'),
    path('course/<int:course_id>/students/', course_students, name='course_students'),
    path('student/<int:student_id>/', student_detail, name='student_detail'),
    path('course/create/',course_create,name='course_create'),
    path('course/<int:course_id>/update/',course_update,name='course_update'),
    path('student/create/',student_create,name='student_create'),
    path('student/<int:student_id>/update/',student_update,name='student_update'),
    path('course/<int:course_id>/delete/', course_delete, name='course_delete'),

]
