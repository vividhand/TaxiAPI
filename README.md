[🇵🇱 Polski](README.md) | [🇷🇺 Русский](README.ru.md) | [en English](README.en.md)
# TaxiAPI

REST API dla systemu obsługi przejazdów taksówkowych, stworzone przy użyciu FastAPI.

---

## Funkcjonalności

- **Pasażer:**
  - Wyszukiwanie dostępnych kierowców
  - Pobieranie informacji o własnym profilu
  - Zamawianie przejazdu pod wskazany adres
  - Dodawanie opinii i ocen kierowcom za zrealizowane przejazdy
  - Przeglądanie wcześniej wystawionych opinii

- **Kierowca:**
  - Akceptowanie przejazdów
  - Pobieranie informacji o aktualnym przejeździe
  - Kończenie przejazdów
  - Przeglądanie własnych opinii i ocen

- **Administrator:**
  - Dodawanie nowych kierowców
  - Blokowanie kierowców
  - Odblokowywanie kierowców

- **Autoryzacja i uwierzytelnianie:**
  - Rejestracja nowych użytkowników
  - Weryfikacja kont użytkowników
  - Ponowne wysyłanie kodu weryfikacyjnego
  - Odświeżanie tokenu dostępu (`access token`) za pomocą tokenu odświeżającego (`refresh token`)
  - Logowanie użytkowników

---

### Technologie

**Język programowania – [Python](https://www.python.org/)**

<img alt="Python" src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Python-logo-notext.svg/1280px-Python-logo-notext.svg.png?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=thumbnail" width="30" height="30"/>

**System zarządzania bazą danych – [SQLite](https://www.sqlite.org/)**

<img alt="SQLite" src="https://cdn.shopaccino.com/igmguru/products/sqlite-course-online-1105552336759641m-69177384097472_l.webp?v=549" width="60" height="45"/>

**[SQLAlchemy](https://www.sqlalchemy.org/)**

<img alt="SQLAlchemy" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRjigSp6PYwwdfWb42MsT5LmWy4kyfBJYZCVXZNlenpCA&s=10" width="60" height="30"/>

**[JSON Web Tokens](https://www.jwt.io/)**

<img alt="JWT" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS2DRF3Tz-_FhNH9B2bYdAAwvrYo_EZ-k1wo5Oc4zR_5W5NEy-Few8ixmk&s=10" width="60" height="30"/>

**[Pydantic](https://docs.pydantic.dev/)**

<img alt="Pydantic" src="https://avatars.githubusercontent.com/u/110818415?s=200&v=4" width="30" height="30"/>

**Pozostałe biblioteki i technologie:**
- `aiosmtplib`
- `bcrypt`
- `password_validator`
- `email_validator`

---

### Struktura projektu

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

- `/api` – główny punkt wejścia aplikacji
- `/auth` – uwierzytelnianie, obsługa tokenów i haseł oraz zależności FastAPI
- `/core` – konfiguracja połączenia z bazą danych oraz klasy wyliczeniowe `enum.Enum`
- `/models` – modele ORM
- `/repositories` – klasy odpowiedzialne za komunikację z bazą danych
- `/routers` – endpointy REST API
- `/schemas` – schematy Pydantic
- `/service` – logika biznesowa aplikacji
- 
---

Tworzenie kluczy .pem:
1) Otwórz PowerShell  
2) Zainstaluj OpenSSL: 
```pwsh
    winget install ShiningLight.OpenSSL.Light
```
3) Dodaj OpenSSL do ścieżki:
```pwsh
    [Environment]::SetEnvironmentVariable(„Path”, $env:Path + „;C:\Program Files\OpenSSL-Win64\bin”, „User”)
```
4) Zamknij i ponownie otwórz PowerShell
5) Przejdź do głównego katalogu projektu:
```pwsh
    cd C:\TaxiAPI
```
6) Utwórz klucz prywatny (nie pokazuj go nikomu):
```pwsh
    openssl genrsa -out certs/private.pem 2048
```
7) Za pomocą klucza prywatnego utwórz klucz publiczny (możesz go udostępniać):
```pwsh
    openssl rsa -in certs/private.pem -pubout -out certs/public.pem
```

---

### Przykładowy plik konfiguracyjny `TaxiAPI/core/.env`

```python
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```

Link do bazy danych sqlite
```python
url = fr"sqlite:///{path}/database.db"
```

Zmienne `SANDBOX_USERNAME` i `SANDBOX_PASSWORD` służą do symulowania wysyłania wiadomości e-mail za pośrednictwem platformy [Mailtrap](https://mailtrap.io/) w pliku `service/send_email.py`.

```python
result = await aiosmtplib.send(
        message,
        hostname="sandbox.smtp.eu.mailtrap.io",
        port=2525,
        username=os.getenv("SANDBOX_USERNAME"),
        password=os.getenv("SANDBOX_PASSWORD"),
        start_tls=True,
        timeout=20
    )
```

---

### Planowany rozwój – wersja 2.0

- [ ] Optymalizacja zapytań SQL
- [ ] Nowe funkcjonalności:
  - [ ] Zarządzanie pojazdami
  - [ ] Dodatkowe opcje konfiguracji i zarządzania kontem
  - [ ] Rozszerzenie uprawnień i funkcjonalności roli administratora

## Instalacja w systemie Windows
1) Zainstaluj Python (wersja co najmniej 3.12) ze strony oficjalnej: https://www.python.org/
2) Koniecznie zaznacz opcję „Add to PATH” | „Dodaj do PATH”  
<img alt="Python" src="https://education.launchcode.org/lchs/_images/win-python-installer.png" width="706" height="449"/>

3) Pobierz projekt z serwisu GitHub na dysk C:\ -> C:\TaxiAPI

4) Przejdź do katalogu głównego projektu i aktywuj wirtualne środowisko Python:
```pwsh
    cd C:\TaxiAPI
    python -m venv venv
    venv\Scripts\activate
```
5) Zainstaluj wszystkie zależności w wirtualnym środowisku:
```pwsh
    python -m pip install -r requirements.txt 
```
6) Zainstaluj openssl:
```pwsh
    winget install ShiningLight.OpenSSL.Light
```
7) Dodaj openssl do path:
```pwsh
    [Environment]::SetEnvironmentVariable(„Path”, $env:Path + „;C:\Program Files\OpenSSL-Win64\bin”, „User”)
```
8) Zamknij i ponownie otwórz PowerShell
9) Przejdź do głównego katalogu projektu:
```pwsh
    cd C:\TaxiAPI
```
10) Utwórz klucz prywatny (nie udostępniaj go nikomu):
```pwsh
    openssl genrsa -out certs/private.pem 2048
```
11) Za pomocą klucza prywatnego utwórz klucz publiczny (możesz go udostępniać):
```pwsh
    openssl rsa -in certs/private.pem -pubout -out certs/public.pem
```
12) Zarejestruj się na stronie https://mailtrap.io/
Utwórz środowisko testowe i dodaj nazwę użytkownika oraz hasło do pliku core/.env
```python
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```
Tutaj będą przychodzić wiadomości.
13) Uruchom Rest API za pomocą uvicorn:
```pwsh
    python -m uvicorn api.main:app --host 127.0.0.1 --port 60000
```
Możesz wybrać dowolny host i port i zastąpić nimi wartości 127.0.0.1 oraz 60000
