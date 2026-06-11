from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('register/', register, name='register'),

    path(
        'dashboard/',
        dashboard,
        name='dashboard'
    ),

    path(
        'upload/',
        upload_document,
        name='upload'
    ),

    path(
    'ask/<int:doc_id>/',
    ask_document,
    name='ask_document'
    ),
    path(
    'summary/<int:doc_id>/',
    generate_summary,
    name='summary'
),
    path(
    'ask-all/',
    ask_all_documents,
    name='ask_all'
),
    path(
    'profile/',
    profile,
    name='profile'
),
    path('logout/', logout_user, name='logout'),
]