import pytest

from main import BooksCollector


@pytest.fixture
def collector():
    return BooksCollector()


@pytest.fixture
def collector_with_books(collector):
    books = {
        'Дюна': 'Фантастика',
        'Оно': 'Ужасы',
        'Шерлок Холмс': 'Детективы',
        'Корпорация монстров': 'Мультфильмы',
        'Двенадцать стульев': 'Комедии',
    }
    for name, genre in books.items():
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
    return collector
