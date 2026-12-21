from django.urls import path
from . import views

urlpatterns = [
    path('jobs/', views.joblist, name='joblist'),
    path('jobs/<int:id>/', views.jobdetail, name='jobdetail'),
    path('addjob/', views.addjob, name='addjob'),
    path('addjobprocess/', views.addjobprocess, name='addjobprocess'),
    path('companyjobs/', views.companyjobs, name='companyjobs'),
    path('applicants/<int:id>/', views.applicants, name='applicants'),
    path('applyprocess/<int:id>/', views.applyprocess, name='applyprocess'),
    path('myapplications/', views.myapplications, name='myapplications'),
    path('updatestatus/<int:id>/<str:status>/', views.updatestatus, name='updatestatus'),
    path('editjob/<int:id>/', views.editjob, name='editjob'),
    path('editjobprocess/<int:id>/', views.editjobprocess, name='editjobprocess'),
    path('deletejob/<int:id>/', views.deletejob, name='deletejob'),
]