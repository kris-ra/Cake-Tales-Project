from django.urls import path

from .import views 

urlpatterns = [
    path('cakes/',views.CakeListCreateView.as_view()),
    path('cakes/<int:id>/',views.CakeRetriveUpdateDestroyView.as_view()),
    path('categories/',views.CategoryListCreateView.as_view()),
    path('categories/<int:id>/',views.CategoryRetriveDestroyUpdate.as_view()),
    path('shapes/',views.ShapeListCreateView.as_view()),
    path('shapes/<int:id>/',views.ShapeRetriveDestroyUpdate.as_view()),
    path('weights/',views.WeightListCreateView.as_view()),
    path('weights/<int:id>/',views.WeightRetriveDestroyUpdate.as_view())

    ]
