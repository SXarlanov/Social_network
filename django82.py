Для работы с базами данных в моделях Django есть встроенный набор методов
Они наследуются от класса models.Model и поддерживают основные операции по обработке данных в БД:
CRUD


CRUD-операции

    Create: Model.objects.create() — создание объекта в базе
    Read: Model.objects.get(id=N) — чтение объекта по его ключу # post = Post.oblects.get(id=1)
    Update: object.property= 'new value' и потом object.save() — изменение объекта # post.objects.name= ""
    Delete: object.delete() — удаление объекта из базы

Python shell
С интерпретатором кода Python, как и со многими другими программами, можно работать через командную строку
Если в консоли выполнить команду $python3 без параметров, то интерпретатор Python запустится
в «интерактивном режиме». Теперь можно ввести в командную строку любые скрипты python —
и они будут выполняться прямо в терминале

Это похоже на работу командной строки, но вместо команд для работы с файлами выполняется программный код,
строчка за строчкой.
Откройте новое окно терминала и посмотрите, как работает python shell

Обратите внимание: переменные, которые вы создали во время работы в python shell, будут доступны до тех пор,
пока вы не закроете окно терминала

# можно использовать User.objects.get(id=1)
>>> me = User.objects.get(pk=1)
>>> me
# python shell сообщает, что переменная me содержит <Объект> класса User,
# а поле username этого объекта равно "admin"
<User: admin>

Класс User предустановлен в Django, и для него настроен вывод на экран именно в таком виде
При создании любого класса можно описать, каким образом объекты этого класса будут выводиться на экран
(например, в python shell или при вызове print(any_object)). Это описывается в «магическом методе» __str__

Новый объект в базе можно создать методом create():

# создаём объект, передаём свойства
>>> new = Post.objects.create(author=me, text="Смотри, этот пост я создал через shell!")
# посмотрим, какой id присвоен этому объекту в базе
>>> new.id
39
# а что в поле text?
>>> new.text
"Смотри, этот пост создан через shell!"
# а что в поле author?
>>> new.author
<User: admin>
# смотрим, что записано в поле username того объекта, на который ссылается поле author
>>> new.author.username
'admin'

Чтобы изменить этот объект, надо присвоить новое значение одному из его полей и вызвать метод save():

# присваиваем новое значение полю text
>>> new.text = "Смотри, этот пост обновлён!"
# но пока что значение изменено лишь в коде. В БД всё ещё хранится старое значение
# чтобы отправить новое значение в базу данных — вызываем метод save()
>>> new.save()

Удалить объект из базы можно методом delete(). При вызове этот метод дополнительно удалит и все связанные объекты,
для которых был задан параметр on_delete=models.CASCADE

>>> new.delete()

Фильтрация объектов
Основная задача при работе с базой — это поиск объектов по заданным признакам.
В SQL за это отвечают команды блока WHERE,
в Django ORM — метод filter()

# найти все объекты, значение поля author у которых равно me
# в этой переменной хранится объект User с pk=1
>>> Post.objects.filter(author=me)
<QuerySet [<Post: Oops, I did it again!>, <Post: Утромъ гольдъ Дерсу Узала...>]>

Если ваш вывод выглядит так <QuerySet [<Post: Post object(39)>, <Post: Post object(40)>]
значит в классе Post не хватает метода __str__ , который нужен для красивого вывода объектов на экран
Добавьте его:

class Post:
    ...
    def __str__(self):
        # выводим текст поста
        return self.text


Увидеть SQL-запрос, который будет отправлен к базе, можно с помощью команды .query:

>>> print(Post.objects.filter(author=me).query)
SELECT "posts_post"."id", "posts_post"."text", "posts_post"."pub_date",
"posts_post"."author_id", "posts_post"."group_id" FROM "posts_post" WHERE
"posts_post"."author_id" = 1

В Django ORM аналог команд WHERE выглядит так: указывается имя поля,
затем два знака подчеркивания __, название фильтра и его значение:

# найти посты, где поле text__содержит строку "again"
>>> Post.objects.filter(text__contains='again')
<QuerySet [<Post: Oops, I did it again!>]>

При запросе указываются именованные параметры функции filter()

Имя параметра состоит из имени поля и суффикса, указывающего, какой оператор применять
Доступные операторы:

    exact — точное совпадение.  «Найти пост, где поле id точно равно 1»
      ORM: Post.objects.filter(id__exact=1) или  Post.objects.filter(id=1)
      На SQL это условие выглядит так: SELECT ... WHERE id = 1.
      Сравнение работает и с None. Выражение  Post.objects.filter(text=None) превратится в
      SELECT ...WHERE text IS NULL
    contains — поиск по тексту в поле text.  «Найти пост, где в поле text есть слово "oops"
    именно в таком регистре»
      ORM: Post.objects.filter(text__contains='oops')
      SQL: SELECT ... WHERE text LIKE '%oops%';
      В большинстве баз данных (например, в MySQL или PostgreSQL) ничего не найдётся:
      регистр символов не совпадает. В посте админа написано "Oops", а в запросе — "oops".
      Однако в нашем проекте установлена СУБД SQLite (Django ставит её по умолчанию),
      и у неё есть неприятная
      особенность: она не различает регистр символов нигде, кроме как в кодировке ASCII
      (а мы все давно уже работаем в UTF-8, ведь в ней есть смайлики 😃)

n — вхождение в множество.  «Найти пост, где значение поля id точно равно одному из значений: 1, 3 или 4»
  ORM: Post.objects.filter(id__in=[1, 3, 4])
  SQL: SELECT ... WHERE id IN (1, 3, 4);
  Если вместо списка будет передана строка, она разобьётся на символы:
  «Найти пост, где значение поля text точно равно "o", "p" или "s"»
  ORM: Post.objects.filter(text__in='oops')
  SQL: SELECT ... WHERE text IN ('o', 'p', 's');
Операторы сравнения
  gt — > (больше),
  gte — >= (больше или равно),
  lt — < (меньше),
  lte — <= (меньше или равно).
  «Найти пост, где значение поля id больше пяти»
  ORM: Post.objects.filter(id__gt=5)
  SQL: SELECT ... WHERE id>5;
Операторы сравнения с началом и концом строки
startswith, endswith
  «Найти посты, где содержимое поля text начинается со строки "Утромъ"»
  ORM: Post.objects.filter(text__startswith="Утромъ")
  SQL: SELECT ... WHERE text LIKE Утромъ% ESCAPE
range — вхождение в диапазон

import datetime
start_date = datetime.date(1890, 1, 1)
end_date = datetime.date(1895, 3, 31)
Post.objects.filter(pub_date__range=(start_date, end_date))
# SQL: SELECT ... WHERE pub_date BETWEEN '1890-01-01' and '1895-03-31';
# выберет посты, опубликованные в диапазоне с 1 января 1890 до 31 марта 1895

При работе с частями дат можно применять дополнительные суффиксы
date, year, month, day, week, week_day, quarter и указывать для них дополнительные условия:

# условия для конкретной даты
Post.objects.filter(pub_date__date=datetime.date(1890, 1, 1))
Post.objects.filter(pub_date__date__lt=datetime.date(1895, 1, 1))
# условия для года и месяца
Post.objects.filter(pub_date__year=1890)
Post.objects.filter(pub_date__month__gte=6)
# условия для квартала
Post.objects.filter(pub_date__quarter=1)

Такой же синтаксис применяется и для времени: hour, minute, second.

    isnull — проверка на пустое значение.
      ORM: Post.objects.filter(pub_date__isnull=True)
      SQL: SELECT ... WHERE pub_date IS NULL;

В одном запросе можно указать несколько условий одновременно
Для этого последовательно вызовите методы filter() с различными параметрами
Будет сгенерирован SQL-запрос, в котором все условия объединены оператором AND

Исключить данные из выборки можно методом exclude()

# выбрать посты, начинающиеся со слова "Утромъ"
# исключить из выборки посты автора me
# и показать только те посты, которые опубликованы не ранее 30 января 1895 года
>>> Post.objects.filter(
...     text__startswith='Утромъ'
... ).exclude(
...     author=me
... ).filter(
...     pub_date__gte=datetime.date(1895, 1, 30)
... )




Сортировка и ограничение количества результатов

order_by('-pub_date') — сортировать результаты по полю pub_date в обратном порядке
(от больших значений к меньшим)

[:11] — вернуть не более одиннадцати результатов из найденных

>>> print(Post.objects.order_by('-pub_date')[:11].query)
SELECT "posts_post"."id", "posts_post"."text", "posts_post"."pub_date",
"posts_post"."author_id", "posts_post"."group_id" FROM "posts_post" ORDER
BY "posts_post"."pub_date" DESC LIMIT 11

Сортировку и ограничение числа возвращаемых результатов можно объединить с фильтрацией:

>>> Post.objects.filter(text__startswith='Утромъ').order_by('-pub_date')[:2]

В Django ORM есть и дополнительный синтаксис, он описан в документации
https://docs.djangoproject.com/en/3.0/topics/db/queries/




Дополнительные возможности ORM

При знакомстве с SQL вы строили запросы через объединение таблиц JOIN
и применяли агрегирующие функции MAX, MIN, COUNT etc

Посмотрим, как эти инструменты работают в Django ORM

Вывод запросов в консоли

>>> import logging
>>> log = logging.getLogger('django.db.backends')
>>> log.setLevel(logging.DEBUG)
>>> log.addHandler(logging.StreamHandler())

Теперь в консоли будут отображаться SQL-запросы, сформированные Django ORM при обращении к базе

Импортируем модели и создадим переменную latest:

>>> from posts.models import Post, User
>>> latest = Post.objects.all()

Однако SQL-запрос не отобразился в консоли! Дело в том, что мы просто создали код запроса,
но никаких данных не запросили. Это достаточно разумная оптимизация:
Django старается лишний раз не дёргать базу

>>> for post in latest:
...     tmp = f'{post.text} Автор {post.author.username}'
...
(0.000) SELECT "posts_post"."id", "posts_post"."text", "posts_post"."pub_date", "posts_post"."author_id", "posts_post"."group_id" FROM "posts_post"; args=()
(0.000) SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" FROM "auth_user" WHERE "auth_user"."id" = 2 LIMIT 21; args=(2,)
[...skip...]

Мы запросили данные для модели Post. Её свойство author — ссылка на модель User,
в author хранится первичный ключ записи из таблицы User

При попытке обработать данные Django поступил как ленивый сотрудник:
ему сказали принести из базы данных содержимое таблицы posts, он сходил и принёс;
ему сказали принести из модели User свойство username, он опять сходил и принёс
За каждой записью он ходил по очереди

А ведь связей может быть несколько: в нашем проекте есть модель для сообществ,
и если будет нужно показать принадлежность поста к сообществу, мы получим ещё один запрос
В результате ресурсоёмкость проекта может увеличиться многократно:
для отображения одной страницы потребуются сотни SQL-запросов!

Поочерёдное получение записей из базы требует гораздо больших ресурсов, чем единый запрос
Нам срочно нужен JOIN для запросов через Django ORM

Загрузка связанных записей
Django предлагает два способа загрузки связанных записей:

    select_related(relation) — загрузка связанных данных с помощью JOIN
    В результате обработки получается один запрос, который, помимо основной модели,
    загружает и связанные данные из дополнительных таблиц
    prefetch_related(relation) — «ленивая» подгрузка связанных данных с помощью дополнительных запросов
    В этом случае Django ORM сперва запрашивает данные из основной таблицы,
    запоминает первичные ключи связанных записей,
    а затем делает ещё один запрос для загрузки связанных данных, ключи которых есть в первой выборке

Если данных мало, то один запрос создаст меньшую нагрузку на базу и на Python,
который потом эти данные будет обрабатывать. Выбор в пользу select_related()

А в ситуации, когда в таблице связанной модели лежат огромные объекты
(например, файлы с картинками или большие тексты), можно оптимизировать нагрузку,
не пересылая одни и те же данные много раз

Представьте, что в модели User, помимо username и прочей служебной информации,
хранятся портреты пользователей, большие картинки. Мы запросили список постов,
и при получении каждого поста мы получаем из связанной таблицы информацию об авторе этого поста
Для тридцати постов информация об авторах будет передана тридцать раз. С картинками.
Но в базе у нас только два автора, и каждый из постов написан одним из них!
Значит, одну и ту же информацию мы запрашиваем многократно, впустую расходуя ресурсы сервера,
увеличивая трафик и время обработки данных

Избежать таких расходов поможет запрос prefetch_related()

Методам select_related() и prefetch_related() параметром передаём имя поля
в котором хранятся ключи связанной модели

>>> related = Post.objects.select_related('author').all()
>>> for post in related:
...     tmp = f'{post.text} Автор {post.author.username}'
...
# запрашиваем данные FROM "posts_post"
# и, дополнительно, данные автора INNER JOIN "auth_user":
# всё в одном запросе
(0.000) SELECT "posts_post"."id", "posts_post"."text", "posts_post"."pub_date", "posts_post"."author_id", "posts_post"."group_id", "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" FROM "posts_post" INNER JOIN "auth_user" ON ("posts_post"."author_id" = "auth_user"."id"); args=()
>>>

А вот так работает prefetch_related:

>>> related = Post.objects.prefetch_related('author').all()
>>> for post in related:
...     tmp = f"{post.text} Автор {post.author.username}"
...
# запрашиваем все посты FROM "posts_post"
(0.000) SELECT "posts_post"."id", "posts_post"."text", "posts_post"."pub_date", "posts_post"."author_id", "posts_post"."group_id" FROM "posts_post"; args=()
# а теперь запрашиваем авторов FROM "auth_user", но только с перечисленными id:
# WHERE "auth_user"."id" IN (1, 2)
# Django ORM получил список необходимых id из результатов первого запроса
(0.000) SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" FROM "auth_user" WHERE "auth_user"."id" IN (1, 2); args=(1, 2)

В этот раз запросов два. Сначала Django ORM запросил посты, а потом — информацию об авторах,
но только о тех, которые упомянуты в результирующей выборке первого запроса
Вызовите цикл ещё раз и обратите внимание на то, сколько запросов будет отправлено к базе
при повторном использовании переменных в зависимости от выбранной стратегии



Агрегирующие функции в Django ORM

C агрегирующими функциями в SQL вы знакомы: они возвращают из БД сумму, максимум или среднее арифметическое
по определённому полю для всех записей в таблице или для выборки:
«SQL, выбери в таблице joke все записи за 1.04.2001 и примени к ним агрегирующую функцию:
найди запись с максимальным значением в столбце likes».
База данных подсчитает и выведет полученные данные в отдельный столбец результирующей выборки
Для группировки строк используется специальный запрос GROUP BY, в котором перечисляются столбцы,
по которым должна идти группировка. Это значит, что если в таблице несколько строк
 с одним и тем же значением в указанном поле, то такие строки объединятся в одну,
 а над другими столбцами можно провести групповые операции.

Слоноводы несколько дней кормят слонов ивовыми вениками и записывают, кто сколько съел

id	date	name	broom
1	2019-08-17	Аристарх	43
2	2019-08-17	Джульетта	38
3	2019-08-17	Кузя	26
4	2019-08-18	Аристарх	35
5	2019-08-18	Джульетта	33
6	2019-08-18	Кузя	19
7	2019-08-19	Аристарх	35
8	2019-08-19	Джульетта	41
9	2019-08-19	Кузя	9
10	2019-08-20	Аристарх	34
11	2019-08-20	Джульетта	42
12	2019-08-20	Кузя	18
13	2019-08-21	Аристарх	44
14	2019-08-21	Джульетта	39
15	2019-08-21	Кузя	23

Затем слоноводы хотят найти для каждого слона день,
когда он съел больше всего, и для этого делают запрос к базе

SELECT date, name, MAX(broom)
FROM brooms
GROUP BY name;

«Под капотом» происходит следующее: сначала в колонке name будут найдены и
сгруппированы все совпадающие записи, получится три группы:

все записи по Аристарху:
id	date	name	broom
1	2019-08-17	Аристарх	43
4	2019-08-18	Аристарх	35
7	2019-08-19	Аристарх	35
10	2019-08-20	Аристарх	34
13	2019-08-21	Аристарх	44

все записи по Джульетте:
id	date	name	broom
2	2019-08-17	Джульетта	38
5	2019-08-18	Джульетта	33
8	2019-08-19	Джульетта	41
11	2019-08-20	Джульетта	42
14	2019-08-21	Джульетта	39

и все записи по Кузе:
id	date	name	broom
3	2019-08-17	Кузя	26
6	2019-08-18	Кузя	19
9	2019-08-19	Кузя	9
12	2019-08-20	Кузя	18
15	2019-08-21	Кузя	23

Затем функция MAX(broom) в каждой из этих групп найдет максимальное значение в колонке broom,
и в результирующую выборку будут выведены имена и найденные значения.
Результат запроса будет таким:

date	name	MAX(broom)
2019-08-21	Аристарх	44
2019-08-20	Джульетта	42
2019-08-17	Кузя	26

Если в БД какого-нибудь магазина в таблице хранятся чеки покупок, можно сгруппировать записи по id покупателя,
после чего применить агрегирующую функцию к полю, где указана цена чека —
и посчитать максимальную или среднюю сумму заказов определённого покупателя


Метод count()
Задача подсчёта записей в таблице или в выборке столь популярна,
что в Django ORM она получила несколько вариантов решения
Чтобы узнать количество полученных строк, можно вызвать метод count() для objects,
дописав его к конструкции, делающей выборку:

#  выбираем посты, опублибликованные позже (gt) июня 1854 года, затем пересчитываем их
>>> Post.objects.filter(pub_date__month__gt=6, pub_date__year=1854).count()

(0.012) SELECT COUNT(*) AS "__count" FROM "posts_post" WHERE (django_datetime_extract('month', "posts_post"."pub_date", 'UTC') > 6 AND "posts_post"."pub_date" BETWEEN '1854-01-01
00:00:00' AND '1854-12-31 23:59:59.999999'); args=(6, '1854-01-01 00:00:00', '1854-12-31 23:59:59.999999')
30

Когда нужно узнать лишь число записей, но сами записи не нужны — не вызывайте метод all(), применяйте count()

# Проверка: есть ли данные в таблице

# Неправильный способ: этот код загружает вообще все данные из таблицы
if User.objects.all():
    print("Пользователи есть")

# Правильный способ: этот код просит базу вернуть число
if User.objects.count():
    print("Пользователи есть")

Метод aggregate()
Метод aggregate() применяет агрегирующие функции к определённой выборке или ко всей таблице.
В Django есть несколько агрегирующих функций, вот самые популярные из них:

    Avg: вернёт среднее значение по указанной колонке в выборке
    Count: вернёт количество записей в выборке, как и метод count(), описанный выше
    Max: вернёт максимальное значение по указанной колонке в выборке
    Min: вернёт минимальное значение по указанной колонке в выборке
    Sum: вернёт сумму значений по указанной колонке в выборке

Эти функции хранятся в модуле  django.db.models, перед применением их надо импортировать в код

Найдём самый большой id и пересчитаем объекты в модели Post при помощи метода aggregate()

>>> from django.db.models import Max, Count
#  найти максимальное значение id для объектов Post
>>> Post.objects.aggregate(Max("id"))
(0.000) SELECT MAX("posts_post"."id") AS "id__max" FROM "posts_post"; args=()
{'id__max': 43}

#  пересчитать объекты id в модели Post
>>> Post.objects.aggregate(Count("id"))
(0.000) SELECT COUNT("posts_post"."id") AS "id__count" FROM "posts_post"; args=()
{'id__count': 37}
37

Связи между таблицами
При создании модели Post мы добавили в неё ссылку на автора, на модель User, и указали related_name="posts"

У модели User автоматически появится свойство posts, оно ссылается на все записи текущего автора

>>> leo = User.objects.get(id=2)
(0.000) SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined" FROM "auth_user" WHERE "auth_user"."id" = 2; args=(2,)
>>> leo.username
'leo'

>>> leo.posts.count()
#  leo.posts — это выборка тех объектов из модели Post,
#  у которых в поле author_id стоит "2" (которые связаны с leo),
#  потому что leo — это объект User с id=2
(0.000) SELECT COUNT(*) AS "__count" FROM "posts_post" WHERE "posts_post"."author_id" = 2; args=(2,)
36

Свойство posts у объекта модели User появилось в результате того, что модель Post ссылается на User

И, благодаря магии ORM, мы можем получить все записи автора, обратившись к свойству posts

Как только вы создаёте в модели поле со ссылкой на другую модель — у второй модели появляется новое свойство,
«обратная связь», и к этому свойству можно обращаться, как к любому другому

Свойства, ссылающиеся на объекты, имеют специальный тип: менеджер объектов
До сих пор мы работали с менеджером объектов objects, делая запросы вида
User.objects.get(id=2) или Post.objects.all().
Свойство posts — такой же менеджер объектов, как и objects, разница лишь в том,
что оно было создано при связывании моделей.
Для менеджеров объектов можно вызывать метод count(), который пересчитает связанные объекты
Django сам разберется, как правильно составить запрос в этом случае.
Чтобы применить агрегирующие функции к связанным данным из других таблиц, запрос делается через аннотирование,
методом annotate()

Метод annotate()
Чтобы получить количество записей, созданных каждым пользователем, нужно сгруппировать несколько таблиц и
добавить объекту новое свойство, которое будет содержать количество связанных с ним объектов в другой таблице

Конечно, можно было бы в цикле пройтись по всем пользователям, вызывая метод count() менеджера объектов posts
Но это создало бы огромную нагрузку на базу и каскад однотипных запросов

В чистом SQL вопрос решается так: в результирующую выборку попадают запрошенные столбцы исходных таблиц и
дополнительные столбцы с результатами вычислений.
Похожим образом работает метод annotate() в ORM, но в результате к полученным объектам добавляется
новое свойство, содержащее результат вычисления.
В следующем примере аргумент posts_count — это имя нового свойства объекта,
оно появится у объектов модели User:

# Достать из модели User все объекты,
    # создать свойство posts_count и записать в него число постов, связанных с автором.
    # posts — это свойство модели User, менеджер объектов
    >>>> annotated_results = User.objects.annotate(posts_count = Count('posts'))
    >>>
    >>> annotated_results
    (0.001) SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined", COUNT("posts_post"."id") AS "posts_count" FROM "auth_user" LEFT OUTER JOIN "posts_post" ON ("auth_user"."id" = "posts_post"."author_id") GROUP BY "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined"  LIMIT 21; args=()
    <QuerySet [<User: admin>, <User: leo>]>


#  перебрать в цикле список пользователей annotated_results
#  и для каждого объекта вывести свойство name
#  и новое свойство posts_count, которое хранит число постов пользователя
>>> for item in annotated_results:
...     print(f'Постов у пользователя {item.username}: {item.posts_count}')
    ...
(0.000) SELECT "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined", COUNT("posts_post"."id") AS "posts_count" FROM "auth_user" LEFT OUTER JOIN "posts_post" ON ("auth_user"."id" = "posts_post"."author_id") GROUP BY "auth_user"."id", "auth_user"."password", "auth_user"."last_login", "auth_user"."is_superuser", "auth_user"."username", "auth_user"."first_name", "auth_user"."last_name", "auth_user"."email", "auth_user"."is_staff", "auth_user"."is_active", "auth_user"."date_joined"; args=()
Постов у пользователя admin: 2
Постов у пользователя leo: 36
#  хорошо, что у нас пока что не 100500 авторов


Разница между annotate() и aggregate()
Метод annotate() возвращает объекты и добавляет к ним новые свойства:

>>> rez = User.objects.annotate(written_posts = Count('posts'))
>>> rez[1].written_posts
36
#  у объекта класса User появилось свойство written_posts,
#  хотя в модели User оно не описано

Метод aggregate() отдает только значение, результат работы агрегирующей функции:

>>> Checks.objects.aggregate(average_price=Avg('price'))
{'average_price': 127.01}

Шаблон

<!DOCTYPE html>
<!-- Based on https://getbootstrap.com/docs/4.4/examples/pricing/ -->
<html lang="ru">
  <head>
    <meta charset="utf-8" />
    <meta
      name="viewport"
      content="width=device-width, initial-scale=1, shrink-to-fit=no"
    />
    <title>Поиск</title>

    <!-- Bootstrap core CSS -->
    <link
      rel="stylesheet"
      href="https://stackpath.bootstrapcdn.com/bootstrap/4.4.1/css/bootstrap.min.css"
      integrity="sha384-Vkoo8x4CGsO3+Hhxv8T/Q5PaXtkKtu6ug5TOeNV6gBiFeWPGFN9MuhOf23Q9Ifjh"
      crossorigin="anonymous"
    />
  </head>

  <body>
  <div class="container">
    <h1>Поиск по записям</h1>

    <div class="card">
      <div class="card-body">

        <form class="form-inline" action="/">
          <div class="form-row">
          <input name="q" class="form-control form-control-lg" type="search"
            placeholder="Поиск" {% if keyword %}value="{{ keyword }}"{% endif %}>
          <button class="btn" type="submit">Найти</button>
          </div>
        </form>
        </div>
      </div>

    <div class="container">
    {% for post in posts %}
    <strong>
        Автор: {{ post.author.get_full_name }},
        Дата публикации: {{ post.pub_date|date:"d M Y" }},
        Группа: {{ post.group.title }}
    </strong>
    <p>{{ post.text|linebreaksbr }}</p>
    <hr>
    {% endfor %}
    </div>

  </div>
  </body>
</html>

view-функция


Напишите поисковую систему.
Обратите внимание на шаблон index.html: теперь он принимает переменную keyword и
в коде появилась поисковая форма.
Допишите код view-функции: она должна вывести на главную страницу посты,
в которых есть запрошенное ключевое слово. Форма отправляет запрос методом GET
Запрос сделайте так, чтобы при обращении к свойствам модели author и group
не порождались дополнительные запросы к базе

from django.shortcuts import render

from .models import Post, User


def index(request):
    keyword = request.GET.get("q", None)
    if keyword:
        posts = ...
    else:
        posts = None

    return render(request, "index.html", {"posts": posts, "keyword": keyword})











from django.shortcuts import render

from .models import Post, User


def index(request):
    keyword = request.GET.get("q", None)
    if keyword:
        posts = Post.objects.select_related('author', 'group').filter(text__contains=keyword)
    else:
        posts = None

    return render(request, "index.html", {"posts": posts, "keyword": keyword})


