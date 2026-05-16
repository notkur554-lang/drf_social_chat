from django_filters.rest_framework import FilterSet
from .models import HashTag, Group


class HashTagFilter(FilterSet):
    class Meta:
        model = HashTag
        fields = {
            'hashtag_name': ['exact'],
        }

class GroupFilter(FilterSet):
    class Meta:
        model = Group
        fields = {
            'group_name': ['exact'],
        }


