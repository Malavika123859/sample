from django.urls import path
from student import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns=[
    path('',views.studhome,name='studhome'),
    path('form',views.form,name='form'),
    path('login_user',views.login_user,name='login_user'),
    path('logout',views.logout,name='logout'),
    path('studenthome',views.studenthome,name='studenthome'),
    path('viewbooks_forstudents',views.viewbooks_forstudents,name='viewbooks_forstudents'),
    path('getboks/<int:id>',views.getboks,name='getboks'),
    path('viewbok',views.viewbok,name='viewbok'),
    path('returnbok/<int:id>',views.returnbok,name='returnbok'),
    path('viewprofile',views.viewprofile,name='viewprofile'),
    path('editprofile/<int:id>',views.editprofile,name='editprofile')

]
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)