from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

# Main Project Views
from . import views as mv

# Admin Views
from Admin import views as av

# User Views
from Users import views as uv


urlpatterns = [

    # ==========================================
    # Django Admin
    # ==========================================
    path(
        'admin/',
        admin.site.urls
    ),


    # ==========================================
    # Main Pages
    # ==========================================
    path(
        '',
        mv.index,
        name='index'
    ),

    path(
        'adminLoginForm',
        mv.adminLoginForm,
        name='adminLoginForm'
    ),

    path(
        'userLoginForm',
        mv.userLoginForm,
        name='userLoginForm'
    ),

    path(
        'userRegisterForm',
        mv.userRegisterForm,
        name='userRegisterForm'
    ),


    # ==========================================
    # Admin URLs
    # ==========================================
    path(
        'adminLoginCheck',
        av.adminLoginCheck,
        name='adminLoginCheck'
    ),

    path(
        'adminHome',
        av.adminHome,
        name='adminHome'
    ),

    path(
        'userList',
        av.userList,
        name='userList'
    ),

    path(
        'activate_user',
        av.activate_user,
        name='activate_user'
    ),

    path(
        'deactivate_user',
        av.deactivate_user,
        name='deactivate_user'
    ),

    path(
        'log',
        av.log,
        name='log'
    ),


    # ==========================================
    # User URLs
    # ==========================================
    path(
        'userRegisterCheck',
        uv.userRegisterCheck,
        name='userRegisterCheck'
    ),

    path(
        'userLoginCheck',
        uv.userLoginCheck,
        name='userLoginCheck'
    ),

    path(
        'userHome',
        uv.userHome,
        name='userHome'
    ),

    path(
        'training',
        uv.training,
        name='training'
    ),

    path(
        'prediction',
        uv.prediction,
        name='prediction'
    ),


    # ==========================================
    # Live Weapon Detection
    # ==========================================
    path(
        'liveDetection',
        uv.liveDetection,
        name='liveDetection'
    ),

    path(
        'livePredict',
        uv.livePredict,
        name='livePredict'
    ),

]


# ==========================================
# Media Files
# ==========================================
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )