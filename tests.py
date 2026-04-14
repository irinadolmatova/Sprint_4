from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    import pytest

#Тест добавления дубликата книги
    def test_add_new_book_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Название')
        collector.add_new_book('Название')  
        assert len(collector.books_genre) == 1

#Тест добавления книги с некорректным названием
    @pytest.mark.parametrize('invalid_name', ['','a'*41, '@!$', None])

    def test_add_new_book_invalid_name(self, invalid_name):
        collector = BooksCollector()
        collector.add_new_book(invalid_name)
        assert invalid_name not in collector.books_genre

#Тест установки корректного жанра для существующей книги
    def test_set_book_genre_valid(self):
        collector = BooksCollector()  
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Фантастика')
        assert collector.get_book_genre('Книга') == 'Фантастика'

#Тест установки жанра для несуществующей книги
    def test_set_book_genre_invalid_book(self):
        collector = BooksCollector()
        collector.set_book_genre('Несуществующая книга', 'Фантастика')
        assert 'Несуществующая книга' not in collector.books_genre

#Тест установки некорректного жанра
    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Название')
        collector.set_book_genre('Название', 'Неизвестный жанр')

        assert collector.get_book_genre('Название') == ''

#Тест получения жанра книги
    def test_get_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('book')
        collector.set_book_genre('book', 'Детективы')
        assert collector.get_book_genre('book') == 'Детективы'

#Тест получения книг определённого жанра
    @pytest.mark.parametrize('genre, books', [
        ('Фантастика', ['Книга 1', 'Книга 2']),
        ('Ужасы', ['Книга 3']),
        ('Неизвестный жанр', []),
    ])
    
    def test_get_books_with_specific_genre(self, genre, books):
        collector = BooksCollector()
        
        collector.add_new_book('Книга 1')
        collector.set_book_genre('Книга 1', 'Фантастика')

        collector.add_new_book('Книга 2')
        collector.set_book_genre('Книга 2', 'Фантастика')

        collector.add_new_book('Книга 3')
        collector.set_book_genre('Книга 3', 'Ужасы')

        assert collector.get_books_with_specific_genre(genre) == books

#Тест получения полного словаря книг с жанрами
    def test_get_books_genre(self):
        collector = BooksCollector()
        expected_dict = {"Книга 1": "Фантастика",
                         "Книга 3": "Ужасы"}
        
        for book, genre in expected_dict.items():
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)

        assert collector.get_books_genre() == expected_dict

#Тест получения книг для детей
    def test_get_books_for_children(self):
        collector = BooksCollector()
        books = [("Детская книга 1", "Мультфильмы"),  
                 ("Детская книга 2", "Комедии"),     
                 ("Взрослая книга 1", "Ужасы"),  
                 ("Взрослая книга 2", "Детективы"), ]

        for book_name, genre in books:
            collector.add_new_book(book_name)
            collector.set_book_genre(book_name, genre)

        assert collector.get_books_for_children() == ['Детская книга 1', 'Детская книга 2']

#Тест добавления книги в избранное (корректный случай)
    def test_add_book_in_favorites_valid(self):
        collector = BooksCollector()
        collector.add_new_book('Любимая книга')
        collector.add_book_in_favorites('Любимая книга')
        assert 'Любимая книга' in collector.favorites()

#Тест добавления несуществующей книги в избранное
    def test_add_book_in_favorites_invalid(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Несуществующая книга')
        assert len(collector.favorites) == 0

#Тест повторного добавления книги в избранное
    def test_add_book_in_favorites_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book('Любимая книга')

        collector.add_book_in_favorites('Любимая книга')
        collector.add_book_in_favorites('Любимая книга')
        assert 'Любимая книга' in collector.favorites and len(collector.favorites) == 1

#Тест удаления книги из избранного
    def test_delete_book_from_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Удаляемая книга')
        collector.add_book_in_favorites('Удаляемая книга')

        collector.delete_book_from_favorites('Удаляемая книга')
        assert 'Удаляемая книга' not in collector.favorites

#Тест удаления книги, которой нет в избранном
    def test_delete_book_from_favorites_not_in_favorites(self, collector):
        collector = BooksCollector()
        collector.delete_book_from_favorites('Не в избранном')
        assert True

#Тест получения списка избранных книг
    def test_get_list_of_favorites_books(self):
        collector = BooksCollector()
        favorite_books = ['Книга 1', 'Книга 2', 'Книга 3']

        for book in favorite_books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)

        assert collector.get_list_of_favorites_books() == favorite_books