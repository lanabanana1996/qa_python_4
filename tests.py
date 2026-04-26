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


@pytest.mark.parametrize('name', ['Дюна', 'А' * 40])
def test_add_new_book_valid_name_added_to_books_genre(collector, name):
    collector.add_new_book(name)

    assert name in collector.get_books_genre()


@pytest.mark.parametrize('name', ['', 'А' * 41])
def test_add_new_book_invalid_name_not_added_to_books_genre(collector, name):
    collector.add_new_book(name)

    assert name not in collector.get_books_genre()


def test_add_new_book_duplicate_book_not_added_twice(collector):
    collector.add_new_book('Дюна')
    collector.add_new_book('Дюна')

    assert collector.get_books_genre() == {'Дюна': ''}


def test_set_book_genre_existing_book_and_valid_genre_sets_genre(collector):
    collector.add_new_book('Дюна')
    collector.set_book_genre('Дюна', 'Фантастика')

    assert collector.get_book_genre('Дюна') == 'Фантастика'


@pytest.mark.parametrize(
    'name, genre',
    [
        ('Неизвестная книга', 'Фантастика'),
        ('Дюна', 'Роман'),
    ],
)
def test_set_book_genre_invalid_data_does_not_set_genre(collector, name, genre):
    collector.add_new_book('Дюна')
    collector.set_book_genre(name, genre)

    assert collector.get_book_genre('Дюна') == ''
    assert 'Неизвестная книга' not in collector.get_books_genre()


@pytest.mark.parametrize(
    'genre, expected_books',
    [
        ('Фантастика', ['Дюна']),
        ('Ужасы', ['Оно']),
        ('Роман', []),
    ],
)
def test_get_books_with_specific_genre_returns_matching_books(
    collector_with_books, genre, expected_books
):
    assert collector_with_books.get_books_with_specific_genre(genre) == expected_books


def test_get_books_genre_returns_current_books_genre_dictionary(collector_with_books):
    assert collector_with_books.get_books_genre() == {
        'Дюна': 'Фантастика',
        'Оно': 'Ужасы',
        'Шерлок Холмс': 'Детективы',
        'Корпорация монстров': 'Мультфильмы',
        'Двенадцать стульев': 'Комедии',
    }


def test_get_books_for_children_returns_books_without_age_rating(collector_with_books):
    assert collector_with_books.get_books_for_children() == [
        'Дюна',
        'Корпорация монстров',
        'Двенадцать стульев',
    ]


def test_add_book_in_favorites_existing_book_added_once(collector):
    collector.add_new_book('Дюна')
    collector.add_book_in_favorites('Дюна')
    collector.add_book_in_favorites('Дюна')
    collector.add_book_in_favorites('Неизвестная книга')

    assert collector.get_list_of_favorites_books() == ['Дюна']


def test_delete_book_from_favorites_existing_book_removes_book(collector):
    collector.add_new_book('Дюна')
    collector.add_new_book('Оно')
    collector.add_book_in_favorites('Дюна')
    collector.add_book_in_favorites('Оно')
    collector.delete_book_from_favorites('Дюна')

    assert collector.get_list_of_favorites_books() == ['Оно']
