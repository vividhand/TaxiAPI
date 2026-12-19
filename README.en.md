[🇵🇱 Polish](README.md) | [🇷🇺 Russian](README.ru.md) | [en English](README.en.md)
# TaxiAPI

A REST API for a taxi service, developed using FastAPI
------------------------------------- ---------------
## Features
- User:
  - Search for available, active drivers
  - View profile information
  - Create a ride to a specified address
  - Add reviews and ratings for drivers on past rides
  - View reviews you’ve written previously
- Driver:
  - Confirm a ride
  - Accept an active ride
  - Complete a ride
  - View your reviews and ratings
- Administrator:
  - Add new drivers
  - Block drivers
  - Unblock drivers
- Authorization:
   - Registering new users
   - User verification
   - Resending the verification code
   - Updating the access token using a refresh token
   - Authorizing users
-------------------------------- --------------------
### Technologies
[Programming language - _Python_](https://www.python.org/ "The official Python website with installation instructions, documentation, new releases, and the community")  
<img alt="Python" src="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c3/Python-logo-notext.svg/1280px-Python-logo-notext.svg.png?utm_source=en.wikipedia.org& utm_campaign=index&utm_content=thumbnail" width="30" height="30"/>  
[Database Management System - _SQLite_](https://www.sqlite.org/ "The official SQLite website with installation instructions, documentation, and a community")  
<img alt="SQLite" src="https://cdn.shopaccino.com/igmguru/products/sqlite-course-online-1105552336759641m-69177384097472_l.webp?v=549" width="60" height="45"/>  
[SQLAlchemy](https://www.sqlalchemy.org/)  
<img alt="SQLAlchemy" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRjigSp6PYwwdfWb42MsT5LmWy4kyfBJYZCVXZNlenpCA&s=10" width="60" height="30"/>  
[JSON Web Tokens](https://www.jwt.io/)  
<img alt="JWT" src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS2DRF3Tz-_FhNH9B2bYdAAwvrYo_EZ-k1wo5Oc4zR_5W5NEy-Few8ixmk&s=10" width="60" height=“30”/>  
[Pydantic](https://avatars.githubusercontent.com/u/110818415?s=200&v=4)  
<img alt="Pydantic" src="https://avatars.githubusercontent.com/u/110818415?s=200&v=4" width="30" height="30"/>

Other libraries and technologies:
- _aiosmtplib_
- _bcrypt_
- _password\_validator_
- _email\_validator_

-----------------------------------
### Project Structure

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
/api - main project entry point
/auth - authentication, token and password handling, and FastAPI dependencies
/certs - .pem keys for access and refresh tokens
/core - database connection and `enum.Enum` classes
/models - ORM models
/repositories - classes for interacting with the database
/routers - endpoints for the REST API
/schemas - PyDantic schemas
/service - project business logic


----------------------------


Creating .pem keys:
1) Open PowerShell
2) Install OpenSSL:
```pwsh
    winget install ShiningLight.OpenSSL.Light
```
3) Add OpenSSL to the PATH:
```pwsh
    [Environment]::SetEnvironmentVariable(“Path”, $env:Path + “;C:\Program Files\OpenSSL-Win64\bin”, “User”)
```
4) Close and reopen PowerShell
5) Navigate to the project's root directory:
```pwsh
    cd C:\TaxiAPI
```
6) Create a private key (Do not show this to anyone):
```pwsh
    openssl genrsa -out certs/private.pem 2048
```
7) Use the private key to create a public key (You can share this):
```pwsh
    openssl rsa -in certs/private.pem -pubout -out certs/public.pem
```


----------------------------


###  Example of the TaxiAPI/core/.env file
```python
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```
The SANDBOX_USERNAME and SANDBOX_PASSWORD variables are used to simulate sending emails on the [mailtrap](https://mailtrap.io/) platform in `service\send_email.py`
```python
    result = await aiosmtplib.send(
        message,
        hostname="sandbox.smtp.mailtrap.io",
        port=2525,
        username=os.getenv(“SANDBOX_USERNAME”),
        password=os.getenv(“SANDBOX_PASSWORD”),
        start_tls=True,
    )
```


----------------------------------------------------
### New Features Expected in Version 2.0

- [ ] Optimization of SQL queries
- [ ] New features:
    - [ ] Vehicle management
    - [ ] Additional account configuration and management features
    - [ ] Additional features for the administrator role
    - [ ] View driver reviews
    - [ ] Export orders and reviews to various file types

## Installation on Windows
1) Install Python (version 3.12 or higher) from the official website: https://www.python.org/
2) Be sure to check the box for “Add to PATH”
<img alt="Python" src="https://education.launchcode.org/lchs/_images/win-python-installer.png" width="706" height="449"/>

3) Download the project from GitHub to the C:\ drive -> C:\TaxiAPI

4) Navigate to the project root and activate the Python virtual environment:
```pwsh
    cd C:\TaxiAPI
    python -m venv venv
    venv\Scripts\activate
```
5) Install all dependencies in the virtual environment:
```pwsh
    python -m pip install -r requirements.txt
```
6) Install OpenSSL:
```pwsh
    winget install ShiningLight.OpenSSL.Light
```
7) Add OpenSSL to the PATH:
```pwsh
    [Environment]::SetEnvironmentVariable(“Path”, $env:Path + “;C:\Program Files\OpenSSL-Win64\bin”, “User”)
```
8) Close and reopen PowerShell
9) Navigate to the project's root directory:
```pwsh
    cd C:\TaxiAPI
```
10) Create a private key (Do not share it with anyone):
```pwsh
    openssl genrsa -out certs/private.pem 2048
```
11) Use the private key to generate a public key (you can share this one):
```pwsh
    openssl rsa -in certs/private.pem -pubout -out certs/public.pem
```
12) Sign up at https://mailtrap.io/
Create a sandbox and add your username and password to core/.env
```python
SANDBOX_USERNAME=username
SANDBOX_PASSWORD=password
```
Emails will be sent here.
13) Run the REST API using uvicorn:
```pwsh
    python -m uvicorn api.main:app --host 127.0.0.1 --port 60000
```
You can choose any host and port and substitute them for 127.0.0.1 and 60000

