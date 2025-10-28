from django.test import TestCase
from django.urls import reverse
from catalog.models import Book, Author


class BookListViewTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Tạo 1 author để gán cho các sách
        author = Author.objects.create(first_name='John', last_name='Doe')

        # Tạo 13 cuốn sách để test phân trang
        number_of_books = 13
        for book_id in range(number_of_books):
            Book.objects.create(
                title=f'Book Title {book_id}',
                summary='Test summary for book.',
                isbn=f'1234567890{book_id}',  # ISBN phải khác nhau
                author=author
            )

    def test_view_url_exists_at_desired_location(self):
        """Kiểm tra URL trực tiếp /catalog/books/ có trả về 200"""
        response = self.client.get('/catalog/books/')
        self.assertEqual(response.status_code, 200)

    def test_view_url_accessible_by_name(self):
        """Kiểm tra URL thông qua tên URL 'books'"""
        response = self.client.get(reverse('books'))
        self.assertEqual(response.status_code, 200)

    def test_view_uses_correct_template(self):
        """Kiểm tra view sử dụng đúng template"""
        response = self.client.get(reverse('books'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'catalog/book_list.html')

    def test_pagination_is_ten(self):
        """Kiểm tra phân trang, trang đầu có 10 items"""
        response = self.client.get(reverse('books'))
        self.assertEqual(response.status_code, 200)
        self.assertTrue('is_paginated' in response.context)
        self.assertTrue(response.context['is_paginated'] is True)
        self.assertTrue(len(response.context['book_list']) == 10)

    def test_lists_all_books(self):
        """Kiểm tra trang 2 còn lại các items (13 – 10 = 3)"""
        response = self.client.get(reverse('books') + '?page=2')
        self.assertEqual(response.status_code, 200)
        self.assertTrue('is_paginated' in response.context)
        self.assertTrue(response.context['is_paginated'] is True)
        self.assertTrue(len(response.context['book_list']) == 3)
