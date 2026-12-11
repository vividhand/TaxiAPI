[🇵🇱 Polski](README.md) | [🇷🇺 Русский](README.ru.md) | [🇬🇧 English](README.en.md)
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

**System zarządzania bazą danych – [PostgreSQL](https://www.postgresql.org/)**

<img alt="PostgreSQL" src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Postgresql_elephant.svg/250px-Postgresql_elephant.svg.png?utm_source=en.wikipedia.org&utm_campaign=parser&utm_content=thumbnail" width="30" height="30"/>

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

---

### Przykładowy plik konfiguracyjny `TaxiAPI/core/.env`

```python
DB_USER=username
DB_PASSWORD=password
DB_HOST=database host
DB_PORT=database port
DB_NAME=database name
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```

Zmienne `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` oraz `DB_NAME` są wykorzystywane do konfiguracji połączenia z bazą danych w pliku `core/setting.py`.

```python
url = f"postgresql://{os.getenv("DB_USER")}:{os.getenv("DB_PASSWORD")}@{os.getenv("DB_HOST")}/{os.getenv("DB_NAME")}"
```

Zmienne `SANDBOX_USERNAME` i `SANDBOX_PASSWORD` służą do symulowania wysyłania wiadomości e-mail za pośrednictwem platformy [Mailtrap](https://mailtrap.io/) w pliku `service/send_email.py`.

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

---

### Planowany rozwój – wersja 2.0

- [ ] Optymalizacja zapytań SQL
- [ ] Nowe funkcjonalności:
  - [ ] Zarządzanie pojazdami
  - [ ] Dodatkowe opcje konfiguracji i zarządzania kontem
  - [ ] Rozszerzenie uprawnień i funkcjonalności roli administratora
  - [ ] Pr
