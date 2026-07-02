from django.urls import path
from librarian import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns=[
   path('',views.home,name='home'),
   path('adminhome',views.adminhome,name='adminhome'),
   # path('login_user',views.login_user,name='login_user'),
   path('categories',views.categories,name='categories'),
   path('books',views.books,name='books'),
   path('viewcategory',views.viewcategory,name='viewcategory'),
   path('getbooks',views.getbooks,name='getbooks'),
   path('viewbooks',views.viewbooks,name='viewbooks'),
   path('deletebooks/<int:id>',views.deletebooks,name='deletebooks'),
   path('editbooks/<int:id>',views.editbooks,name='editbooks'),
   path('viewreturn',views.viewreturn,name='viewreturn'),
   path('accepted/<int:id>',views.accepted,name='accepted'),
   path('forgot',views.forgot,name='forgot'),
   path('reset',views.reset,name='reset'),
   path('new',views.new,name='new')

   



]
urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)