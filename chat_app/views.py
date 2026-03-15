from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .pagination import PostPagination

from .serializers import (UserProfileSerializers,HashTagSerializers,CitySerializers,
                          PostListSerializers,PostDetailSerializers,CommentSerializers,
                          PostVideoSerializers,PostImageSerializers,StorySerializers,HistorySerializers,
                          StoryMarkSerializers,FollowingSerializers,FavoriteSerializers,
                          GroupListSerializers,GroupDetailSerializers,ChatGroupSerializers,
                          PersonalChatListSerializers,PersonalChatDetailSerializers,LoginSerializer,RegisterSerializer)


from rest_framework import viewsets,generics,status
from .models import (UserProfile,HashTag,City,Post,PostImage,PostVideo,Story,History,StoryMark,Favorite,
                     Following,Group,ChatGroup,PersonalChat,Comment)


from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)




class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['username']
    ordering_fields = ['username']



class HashTagViewSet(viewsets.ModelViewSet):
    queryset = HashTag.objects.all()
    serializer_class = HashTagSerializers


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializers

class PostListViewSet(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializers
    pagination_class = PostPagination
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['username']
    ordering_fields = ['username']

class PostDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializers


class PostVideoViewSet(viewsets.ModelViewSet):
    queryset = PostVideo.objects.all()
    serializer_class = PostVideoSerializers


class PostImageViewSet(viewsets.ModelViewSet):
    queryset = PostImage.objects.all()
    serializer_class = PostImageSerializers

class StoryViewSet(viewsets.ModelViewSet):
    queryset = Story.objects.all()
    serializer_class = StorySerializers


class HistoryViewSet(viewsets.ModelViewSet):
    queryset = History.objects.all()
    serializer_class = HistorySerializers

class StoryMarkViewSet(viewsets.ModelViewSet):
    queryset = StoryMark.objects.all()
    serializer_class = StoryMarkSerializers

class FollowingViewSet(viewsets.ModelViewSet):
    queryset = Following.objects.all()
    serializer_class = FollowingSerializers

class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializers

class GroupListViewSet(generics.ListCreateAPIView):
    queryset = Group.objects.all()
    serializer_class = GroupListSerializers

class GroupDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = Group.objects.all()
    serializer_class = GroupDetailSerializers

class ChatGroupViewSet(viewsets.ModelViewSet):
    queryset = ChatGroup.objects.all()
    serializer_class = ChatGroupSerializers


class PersonalChatListViewSet(generics.ListCreateAPIView):
    queryset = PersonalChat.objects.all()
    serializer_class = PersonalChatListSerializers


class PersonalChatDetailViewSet(generics.RetrieveUpdateDestroyAPIView):
    queryset = PersonalChat.objects.all()
    serializer_class = PersonalChatDetailSerializers