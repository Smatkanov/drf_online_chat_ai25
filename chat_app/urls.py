
from .views import (UserProfileViewSet,HashTagViewSet,CityViewSet,PostListViewSet,PostDetailViewSet,
                    PostVideoViewSet,PostImageViewSet,StoryViewSet,HistoryViewSet,StoryMarkViewSet,
                    FollowingViewSet,FavoriteViewSet,GroupListViewSet,GroupDetailViewSet,ChatGroupViewSet,
                    PersonalChatListViewSet,PersonalChatDetailViewSet,CommentViewSet,RegisterView,
                    CustomLoginView,LogoutView)

from rest_framework import routers
from django.urls import include,path

router = routers.DefaultRouter()

router.register('user_profile', UserProfileViewSet, basename='user_profile')
router.register('hashtag', HashTagViewSet, basename='hashtag')
router.register('city', CityViewSet, basename='city')
router.register('post_video', PostVideoViewSet, basename='post_video')
router.register('post_image', PostImageViewSet, basename='post_image')
router.register('story', StoryViewSet, basename='story')
router.register('history', HistoryViewSet, basename='history')
router.register('story_mark', StoryMarkViewSet, basename='story_mark')
router.register('following', FollowingViewSet, basename='following')
router.register('favorite', FavoriteViewSet, basename='favorite')
router.register('chat_group', ChatGroupViewSet, basename='chat_group')
router.register('comment',CommentViewSet,basename='comment')

urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('post/',PostListViewSet.as_view(), name='post-list'),
    path('post/<int:pk>/',PostDetailViewSet.as_view(), name='post-detail'),

    path('group/', GroupListViewSet.as_view(), name='group-list'),
    path('group/<int:pk>/', GroupDetailViewSet.as_view(), name='group-detail'),

    path('personal_chat/', PersonalChatListViewSet.as_view(), name='personal_chat-list'),
    path('personal_chat/<int:pk>/', PersonalChatDetailViewSet.as_view(), name='personal_chat-detail'),

]
