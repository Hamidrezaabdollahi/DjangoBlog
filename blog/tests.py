from django.test import TestCase
from django.contrib.auth.models import User
from .models import Post
from django.shortcuts import reverse


class PostTestClass(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create(username='hamid')
        cls.post = Post.objects.create(
            title="title1",
            text="text1",
            author=cls.user,
            status=Post.POST_STATUS[0][0],
        )
        cls.post2 = Post.objects.create(
            title="title2",
            text="text2",
            author=cls.user,
            status=Post.POST_STATUS[1][0],
        )

    def test_str_equals_post_title(self):
        post = self.post
        self.assertEquals(str(post), post.title)

    def test_posts_list_url(self):
        res = self.client.get('/blogs/')
        self.assertEquals(res.status_code, 200)

    def test_posts_list_url_reverse(self):
        res = self.client.get(reverse('posts_list'))
        self.assertEquals(res.status_code, 200)

    def test_post_title_in_posts_list(self):
        res = self.client.get(reverse('posts_list'))
        self.assertContains(res, self.post2.title)

    def test_post_detail_url(self):
        res = self.client.get(reverse('post_detail', args=[self.post.id]))
        self.assertContains(res, self.post.title)
        self.assertContains(res, self.post.text)

    def test_404_for_not_found_view(self):
        res = self.client.get(reverse('post_detail', args=[88]))
        self.assertEquals(res.status_code, 404)

    def test_not_showing_draft_posts(self):
        res = self.client.get(reverse('posts_list'))
        self.assertContains(res, self.post2.title)
        self.assertNotContains(res, self.post.title)

    def test_create_post(self):
        url = reverse('post_create')
        res = self.client.post(url, {
            'title': 'new one title',
            'text': 'new one text',
            'status': 'pub',
            'author': self.user.id,
        })
        self.assertEquals(res.status_code, 302)
        self.assertEquals(Post.objects.last().title, 'new one title')
        self.assertEquals(Post.objects.last().text, 'new one text')

    def test_update_post(self):
        url = reverse('post_update', args=[self.post2.id])
        res = self.client.post(url, {
            'title': 'post1 updated title',
            'text': 'post1 updated text',
            'status': 'pub',
            'author': self.user.id,
        })
        self.assertEquals(res.status_code, 302)
        self.assertEquals(Post.objects.last().title, 'post1 updated title')
        self.assertEquals(Post.objects.last().text, 'post1 updated text')

    def test_delete_post(self):
        url = reverse('post_delete', args=[self.post2.id])
        res = self.client.post(url)
        self.assertEquals(res.status_code, 302)

