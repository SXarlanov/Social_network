# python manage.py runserver              запуск сервера
# python .\manage.py startapp posts       создание приложения
# pip freeze                              версия
# .\.venv\Scripts\activate                активация виртуального окружения
# phyton -m venv.venv                     запуск виртуального окружения
# git push                                отправка изменений в гит
# cat                                     читает файлы
# git clone                               склонировать
# path('', include('posts.urls'))         подключения нового приложения (посты)
# ALTER TABLE movies ADD COLUMN 'gross' DECIMAL
# source .new_venv/Scripts/activate       активация вирт окружения
# python3 -m venv .new_venv               установка вирт окружения
# pip freeze                              посмотреть зависимости
# pip install -r requirement.txt          установить зависимости из файла
# [os.path.join(BASE_DIR, 'templates')]     подключение templates к проекту

# Процессор шаблонов упрощает и унифицирует обращение к свойствам и ключам переданных объектов. 
# Он на лету определяет, что следует вызвать: свойство объекта, значение по ключу из словаря или метод. 
# Обратиться к элементу словаря, свойству объекта или элементу списка можно через точечную нотацию:
# {{ var_dict.key }} — обращение к ключу вложенного словаря
# {{ var_instance.attribute }} — обращение к свойству или методу класса
# {{ var_list.0 }} — обращение к элементу списка
    #                 шаблон куда передается
    # return render(request, 'posts/index.html', context)
# python manage.py startapp users создаст папку юзерс со всеми шаблонами