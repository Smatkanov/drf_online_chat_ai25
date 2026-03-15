from django.contrib import admin

from .models import (UserProfile,HashTag,City,Post,PostVideo,PostImage,
                     Story,History,StoryMark,Following,Favorite,Group,ChatGroup,
                     PersonalChat,Comment)

class PostImageInline(admin.TabularInline):
    model = PostImage
    extra = 1


class PostVideoInline(admin.TabularInline):
    model = PostVideo
    extra = 1


class PostAdmin(admin.ModelAdmin):
    inlines = [PostImageInline,PostVideoInline]


admin.site.register(UserProfile)
admin.site.register(City)
admin.site.register(HashTag)
admin.site.register(Post,PostAdmin)
admin.site.register(Story)
admin.site.register(History)
admin.site.register(StoryMark)
admin.site.register(Favorite)
admin.site.register(Following)
admin.site.register(Group)
admin.site.register(ChatGroup)
admin.site.register(PersonalChat)
admin.site.register(Comment)

