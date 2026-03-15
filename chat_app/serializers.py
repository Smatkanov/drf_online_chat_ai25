from .models import (UserProfile, HashTag, City, Post, PostVideo, PostImage,
                     Story, History, StoryMark, Following, Favorite, Group, ChatGroup,
                     PersonalChat, Comment)

from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', ]
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user




class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class FollowingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Following
        fields = '__all__'


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','username']

class HashTagSerializers(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = '__all__'

class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = '__all__'

class PostVideoSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostVideo
        fields = ['post','video']

class PostImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = PostImage
        fields = ['post','image']

class FavoriteSerializers(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = ['user','post','like']

class CommentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'


class PostListSerializers(serializers.ModelSerializer):
    post_video = PostVideoSerializers(read_only=True,many=True)
    post_image = PostImageSerializers(read_only=True,many=True)
    class Meta:
        model = Post
        fields = ['id','post_video','post_image']

class PostDetailSerializers(serializers.ModelSerializer):
    post_video = PostVideoSerializers(read_only=True, many=True)
    post_image = PostImageSerializers(read_only=True, many=True)
    post_comment = CommentSerializers(read_only=True, many=True)
    favorite = FavoriteSerializers(read_only=True, many=True)
    hashtag = HashTagSerializers()

    class Meta:
        model = Post
        fields = ['id','post_image','post_video','post_comment','hashtag','city',
                  'favorite','created_at']


class StoryMarkSerializers(serializers.ModelSerializer):
    class Meta:
        model = StoryMark
        fields = '__all__'

class StorySerializers(serializers.ModelSerializer):
    story_mark = StoryMarkSerializers(read_only=True,many=True)
    class Meta:
        model = Story
        fields = ['id','user']

class HistorySerializers(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'


class GroupListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = ['id','group_name','group_image']

class ChatGroupSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model = ChatGroup
        fields = ['id','user','text','image','video','voice','created_at']


class GroupDetailSerializers(serializers.ModelSerializer):
    chat_group = ChatGroupSimpleSerializers(read_only=True, many=True)
    class Meta:
        model = Group
        fields = ['id','group_name','group_image','chat_group']


class ChatGroupSerializers(serializers.ModelSerializer):
    class Meta:
        model = ChatGroup
        fields = '__all__'


class PersonalChatListSerializers(serializers.ModelSerializer):
    class Meta:
        model = PersonalChat
        fields = ['id','user_1','user_2']

class PersonalChatDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = PersonalChat
        fields = ['id','text','image','video','voice']