from .views import (UserProfileViewSet, HashTagViewSet, PostViewSet, PostImageViewSet, PostVideoViewSet, CityViewSet, StoryViewSet,
                    StoryMarkViewSet, HistoryViewSet, FollowingViewSet, GroupViewSet, GroupMemberViewSet, GroupChatViewSet,DirectChatViewSet,PostLikeViewSet,
                    RegisterView, CustomLoginView, LogoutView, PostCommentViewSet,CommentLikeViewSet)
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user_profile')
router.register(r'hashtag', HashTagViewSet, basename='hashtag')
router.register(r'post', PostViewSet, basename='post')
router.register(r'post_image', PostImageViewSet, basename='post_image')
router.register(r'post_video', PostVideoViewSet, basename='post_video')
router.register(r'city', CityViewSet, basename='city')
router.register(r'story', StoryViewSet, basename='story')
router.register(r'story_mark', StoryMarkViewSet, basename='story_mark')
router.register(r'history', HistoryViewSet, basename='history')
router.register(r'following', FollowingViewSet, basename='following')
router.register(r'group', GroupViewSet, basename='group')
router.register(r'group_member', GroupMemberViewSet, basename='group_member')
router.register(r'group_chat', GroupChatViewSet, basename='group_chat')
router.register(r'direct_chat', DirectChatViewSet, basename='direct_chat')
router.register(r'post_like', PostLikeViewSet, basename='post_like')
router.register(r'post_comment', PostCommentViewSet, basename='post_comment')
router.register(r'comment_like', CommentLikeViewSet, basename='comment_like')

urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]








