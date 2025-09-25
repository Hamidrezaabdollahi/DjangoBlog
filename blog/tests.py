from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post
from django.shortcuts import reverse


class PostTestClass(TestCase):
    def setUp(self):
        self.user = User.objects.create(username='hamid')
        self.post = Post.objects.create(
            title="title1",
            text="text1",
            author=self.user,
            status=Post.POST_STATUS[0],
        )

    def test_posts_list_url(self):
        res = self.client.get('/blogs/')
        self.assertEquals(res.status_code, 200)

    def test_posts_list_url_reverse(self):
        res = self.client.get(reverse('posts_list'))
        self.assertEquals(res.status_code, 200)

    def test_post_title_in_posts_list(self):
        res = self.client.get(reverse('posts_list'))
        self.assertContains(res, self.post.title)

    def test_post_detail_url(self):
        res = self.client.get(reverse('post_detail', args=[self.post.id]))
        self.assertContains(res, self.post.title)
        self.assertContains(res, self.post.text)

    def test_404_for_not_found_view(self):
        res = self.client.get(reverse('post_detail', args=[88]))
        self.assertEquals(res.status_code, 404)

