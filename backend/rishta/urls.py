from django.urls import path
from . import views

urlpatterns = [
    path("", views.api_info, name="api_info"),
    path("process/", views.ProcessMessageView.as_view(), name="process_message"),
    path("profiles/", views.RishtaProfileListView.as_view(), name="profile_list"),
    path(
        "profiles/<int:pk>/",
        views.RishtaProfileDetailView.as_view(),
        name="profile_detail",
    ),
]
