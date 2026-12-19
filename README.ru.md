[🇵🇱 Polski](README.md) | [🇷🇺 Русский](README.ru.md) | [en English](README.en.md)
# TaxiAPI

REST API для сервиса такси, разработанный с помощью FastAPI  
----------------------------------------------------
## Возможности
- Пользователь:
  - Поиск свободных активных водителей
  - Получение информации о своём профиле
  - Создание поездки на указанный адрес
  - Добавление отзывов и оценок водителю к прошедшим заказам
  - Просмотр своих написанных ранее отзывов
- Водитель:
  - Подтверждение поездки
  - Получение активной поездки
  - Завершение поездки
  - Просмотр своих отзывов и оценки
- Администратор:
  - Добавление новых водителей
  - Блокировка водителей
  - Разблокировка водителей
- Авторизация:
   - Регистрация новых пользователей
   - Верификация пользователя
   - Повторная отправка кода верификации
   - Обновление access token спомощью refresh token
   - Авторизация пользователей  
----------------------------------------------------
### Технологии  
[Язык программирования - _Python_](https://www.python.org/ "Официальный сайт python с инструкцией по установке, документацией, новыми релизами и сообществом")  
<img alt="Python" src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Python-logo-notext.svg/1280px-Python-logo-notext.svg.png?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=thumbnail" width="30" height="30"/>  
[Система управления базой данных - _SQLite_](https://www.sqlite.org/ "Официальный сайт sqlite с инструкцией по установке, документацией и сообществом")  
<img alt="SQLite" src="https://cdn.shopaccino.com/igmguru/products/sqlite-course-online-1105552336759641m-69177384097472_l.webp?v=549" width="60" height="45"/>  
[SQLAlchemy](https://www.sqlalchemy.org/)  
<img alt="SQLAlchemy" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRjigSp6PYwwdfWb42MsT5LmWy4kyfBJYZCVXZNlenpCA&s=10" width="60" height="30"/>  
[JSON Web Tokens](https://www.jwt.io/)  
<img alt="JWT" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS2DRF3Tz-_FhNH9B2bYdAAwvrYo_EZ-k1wo5Oc4zR_5W5NEy-Few8ixmk&s=10" width="60" height="30"/>  
[Pydantic](https://avatars.githubusercontent.com/u/110818415?s=200&v=4)  
<img alt="Pydantic" src="https://avatars.githubusercontent.com/u/110818415?s=200&v=4" width="30" height="30"/>

Другие библиотеки и технологии:  
- _aiosmtplib_
- _bcrypt_
- _password\_validator_
- _email\_validator_  

-----------------------------------
### Структура проекта

```text
TaxiAPI/
|--- api/
|--- auth/
|--- core/
|--- models/
|--- repositories/
|--- routers/
|--- schemas/
|--- service/
```
---------------------------------
/api - основной запуск проекта  
/auth - аутентификация, работа с токенами, паролями и зависимости FastAPI
/certs - .pem ключи для access и refresh token
/core - подключение к СУБД и `enum.Enum` классы  
/models - orm модели  
/repositories - классы для взаимодействия с базой данных  
/routers - endpoints для RestAPI  
/schemas - pydantic схемы  
/service - бизнес логика проекта


----------------------------


Создание .pem ключей:
1) Откройте powershell  
2) Установка openssl: 
```pwsh
    winget install ShiningLight.OpenSSL.Light
```
3) Добавьте openssl в path:
```pwsh
    [Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\Program Files\OpenSSL-Win64\bin", "User")
```
4) Закройте и заного откройте powershell
5) Перейдите в основную директорию проекта:
```pwsh
    cd C:\TaxiAPI
```
6) Создайте приватный ключ(Не показывайте его никому):
```pwsh
    openssl genrsa -out certs/private.pem 2048
```
7) С помощью приватного ключа создайте публичный ключ(Можете им делится):
```pwsh
    openssl rsa -in certs/private.pem -pubout -out certs/public.pem
```


----------------------------


###  Пример TaxiAPI/core/.env файла
```python
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```
Переменные SANDBOX_USERNAME, SANDBOX_PASSWORD используеться для имитации отправки електронных писем на платформе [mailtrap](https://mailtrap.io/) в `service\send_email.py`  
```python
    result = await aiosmtplib.send(
        message,
        hostname="sandbox.smtp.mailtrap.io",
        port=2525,
        username=os.getenv("SANDBOX_USERNAME"),
        password=os.getenv("SANDBOX_PASSWORD"),
        start_tls=True,
    )
```


----------------------------------------------------
  
  
### Новый функционал ожидаемый к version 2.0

- [ ] Оптимизация sql-запросов
- [ ] Новые функции:
    - [ ] Управление машинами
    - [ ] Дополнительные функции настройки и управления аккаунта
    - [ ] Дополнительный функционал административной роли
    - [ ] Просмотр отзывов водителя
    - [ ] Экспорт заказов и отзывов в разные типы файлов

## Установка на Windows
1) Установите Python(Не ниже 3.12) с оффициальной страници: https://www.python.org/  
2) Обязательно поставьте галочку на Add to PATH | Добавить в PATH  
<img alt="Python" src="https://education.launchcode.org/lchs/_images/win-python-installer.png" width="706" height="449"/>

3) Скачайте проект с github на диск C:\ -> C:\TaxiAPI

4) Перейдите в корень проекта и активируйте виртуальное окружение python:  
```pwsh
    cd C:\TaxiAPI
    python -m venv venv
    venv\Scripts\activate
```  
5) Установите все зависимости в виртуальное окружение:  
```pwsh
    python -m pip install -r requirements.txt 
```  
6) Установите openssl:
```pwsh
    winget install ShiningLight.OpenSSL.Light
```  
7) Добавьте openssl в path:
```pwsh
    [Environment]::SetEnvironmentVariable("Path", $env:Path + ";C:\Program Files\OpenSSL-Win64\bin", "User")
```  
8) Закройте и заного откройте powershell  
9) Перейдите в основную директорию проекта:
```pwsh
    cd C:\TaxiAPI
```  
10) Создайте приватный ключ(Не показывайте его никому):
```pwsh
    openssl genrsa -out certs/private.pem 2048
```  
11) С помощью приватного ключа создайте публичный ключ(Можете им делится):
```pwsh
    openssl rsa -in certs/private.pem -pubout -out certs/public.pem
```  
12) Зарегестрируйтесь на https://mailtrap.io/
Создайте песочницу и добавьте username и password в core/.env
```python
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```
Сюда будут приходить письма.
13) Запустите Rest API через uvicorn:
```pwsh
    python -m uvicorn api.main:app --host 127.0.0.1 --port 60000
```
Можете выбрать любой хост и порт и подставить его место 127.0.0.1 и 60000
