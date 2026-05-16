from django.contrib import admin
from .models import (UserProfile, HashTag, Post, PostImage, PostVideo, City, Story, StoryMark,
                     History, Following, Group, GroupMember, GroupChat, DirectChat, PostLike,PostComment,CommentLike)

class PostImageInline(admin.TabularInline):
    model = PostImage
    extra = 1
class PostVideoInline(admin.TabularInline):
    model = PostVideo
    extra = 1

class PostAdmin(admin.ModelAdmin):
    inlines = [PostImageInline, PostVideoInline]

class StoryMarkInline(admin.TabularInline):
    model = StoryMark
    extra = 1

class StoryAdmin(admin.ModelAdmin):
    inlines = [StoryMarkInline]


admin.site.register(UserProfile)
admin.site.register(HashTag)
admin.site.register(Post, PostAdmin)
admin.site.register(City)
admin.site.register(Story, StoryAdmin)
admin.site.register(History)
admin.site.register(Following)
admin.site.register(Group)
admin.site.register(GroupMember)
admin.site.register(GroupChat)
admin.site.register(DirectChat)
admin.site.register(PostLike)
admin.site.register(PostComment)
admin.site.register(CommentLike)












