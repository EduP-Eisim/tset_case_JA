"""

Реализовать функцию (или тело функции), которая проверяет на изоморфность два слова. Пояснение: строки s и t называются изоморфными, если все вхождения каждого символа строки s можно последовательно заменить другим символом и получить строку t. Порядок символов при этом должен сохраняться, а замена — быть уникальной. Так, два разных символа строки s нельзя заменить одним и тем же символом из строки t, а вот одинаковые символы в строке s должны заменяться одним и тем же символом.
# Пример:
s = 'paper'
t = 'title'
print(is_isomorphic(s, t))
# Вывод:
True
Оценить оптимальность решения по времени и памяти и прикрепить текст кода.


"""

"""
Идея:
Построить маску для каждого слова по следующему принципу:
1. Первая буква кодируется нулем;
2. Каждая новая буква кодируется следующей по значению цифрой
"""

class IsomorphicCalculator:

    @classmethod
    def vectorize(cls, word: str) -> list[int]:
        vector = []
        index_dict = dict()
        for char in word:
            index_dict.setdefault(char, len(index_dict))
            vector.append(index_dict[char])
        return vector

    @classmethod
    def is_isomorphic(cls, first: str, second: str, /) -> bool:
        first_v = cls.vectorize(first.lower())
        second_v = cls.vectorize(second.lower())

        return first_v == second_v