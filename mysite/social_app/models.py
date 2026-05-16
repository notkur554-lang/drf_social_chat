from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0)
    phone_number = PhoneNumberField(region='KG', default='+996')
    profile_image = models.ImageField(upload_to='profile_image/', null=True, blank=True)
    bio = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name = 'Адам'
        verbose_name_plural = 'Адамдар'

class HashTag(models.Model):
    hashtag_name = models.CharField(max_length=32, unique=True)



class Post(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, verbose_name='Адам')
    text = models.TextField(null=True, blank=True, verbose_name='Текст')
    hashtag = models.ManyToManyField(HashTag, verbose_name='Тег #', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Постор'

    def __str__(self):
        return f'{self.user}: {self.text}'

class PostImage(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='post_images')

class PostVideo(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    video = models.FileField(upload_to='post_videos')

class PostLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

class PostComment(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    comment = models.TextField()

class CommentLike(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.ForeignKey(PostComment, on_delete=models.CASCADE)
    like = models.BooleanField(default=False, null=True, blank=True)
    text = models.TextField(null=True, blank=True)


class City(models.Model):
    city_name = models.CharField(max_length=32)
    city_url = models.URLField()


class Story(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='story_images/', null=True, blank=True)
    video = models.FileField(upload_to='story_videos/', null=True, blank=True)
    text = models.TextField(null=True, blank=True)
    city = models.ManyToManyField(City, null=True, blank=True)
    created_at = models.TimeField(auto_now_add=True)

class StoryMark(models.Model):
    story = models.ForeignKey(Story, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

class History(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    story = models.ForeignKey(Story, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True)

class Following(models.Model):
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='follower')
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='following')

class Group(models.Model):
    group_name = models.CharField(max_length=32)
    group_image = models.ImageField(upload_to='group_images/', null=True, blank=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

class GroupMember(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)


class GroupChat(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    member = models.ForeignKey(GroupMember, on_delete=models.CASCADE)
    text = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='group_chat_images/', null=True, blank=True)
    video = models.FileField(upload_to='group_chat_videos/', null=True, blank=True)
    voice = models.FileField(upload_to='group_chat_voice/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class DirectChat(models.Model):
    user_1 = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_1')
    user_2 = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_2')
    text = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='group_chat_images/', null=True, blank=True)
    video = models.FileField(upload_to='group_chat_videos/', null=True, blank=True)
    voice = models.FileField(upload_to='group_chat_voice/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)











