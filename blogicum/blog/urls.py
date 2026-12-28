from django.urls import path

from .views import (
    category_posts,
    comment_create,
    comment_delete,
    comment_edit,
    index,
    post_create,
    post_delete,
    post_detail,
    post_edit,
)

app_name = 'blog'

urlpatterns = [
    path('posts/create/', post_create, name='create_post'),
    path('posts/<int:post_id>/', post_detail, name='post_detail'),
    path('posts/<int:post_id>/edit/', post_edit, name='edit_post'),
    path('posts/<int:post_id>/delete/', post_delete, name='delete_post'),
    path('posts/<int:post_id>/comment/', comment_create, name='add_comment'),
    path(
        'posts/<int:post_id>/edit_comment/<int:comment_id>/',
        comment_edit,
        name='edit_comment',
    ),
    path(
        'posts/<int:post_id>/delete_comment/<int:comment_id>/',
        comment_delete,
        name='delete_comment',
    ),
    path(
        'category/<slug:category_slug>/',
        category_posts,
        name='category_posts',
    ),
    path('', index, name='index'),
]