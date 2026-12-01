# SkillBridge – User Authentication API

A backend authentication system built using **FastAPI, PostgreSQL, SQLModel, and JWT**. This project focuses on implementing a secure user registration and login workflow, token-based authentication, protected endpoints, and user profile management.

## 🚀 Features

- **User Registration:** Register new users with name, email, username, and password.
- **Duplicate Account Detection:** Prevent registration with an existing email or username.
- **Password Hashing:** Securely hash passwords using Bcrypt before storing them in PostgreSQL.
- **User Login:** Authenticate users by verifying their credentials against stored password hashes.
- **JWT Authentication:** Generate signed JSON Web Tokens with configurable expiration.
- **Token Validation:** Decode and validate JWTs, including signature and expiration checks.
- **Protected Routes:** Restrict access to authenticated users using OAuth2 Bearer token authentication.
- **Reusable Dependencies:** Implement reusable dependencies to extract token data and identify the currently authenticated user.
- **Profile Retrieval:** Allow authenticated users to retrieve their own profile.
- **Profile Updates:** Allow users to update selected profile information through partial updates.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend API framework |
| PostgreSQL | Relational database |
| SQLModel | Database models and ORM |
| SQLAlchemy | Asynchronous database operations |
| Pydantic | Request and response validation |
| Passlib + Bcrypt | Password hashing and verification |
| PyJWT | JWT generation and validation |
| OAuth2PasswordBearer | Bearer token extraction |
| AsyncPG | Asynchronous PostgreSQL driver |
| Uvicorn | ASGI server |
| Rich | Terminal output formatting |

## 📁 Project Structure

```text
SkillBridge/
│
├── app/
│   │
│   ├── dependencies/
│   │   ├── get_user.py
│   │   └── token_data.py
│   │
│   ├── models/
│   │   ├── database.py
│   │   └── schema.py
│   │
│   ├── routes/
│   │   ├── signup.py
│   │   ├── login.py
│   │   └── myprofile.py
│   │
│   ├── services/
│   │   ├── sessions.py
│   │   └── lifespan.py
│   │
│   └── utils/
│       ├── bearer.py
│       └── token.py
│
├── main.py
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd SkillBridge
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/skillbridge

JWT_SECRET_KEY=your_long_random_secret_key
```

Replace the database credentials with your PostgreSQL configuration.

Generate a strong JWT secret key and keep it private.

### 5. Create the PostgreSQL database

Create a database named `skillbridge` in PostgreSQL, or use another database name and update your `DATABASE_URL` accordingly.

### 6. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## 📡 API Endpoints

### Authentication

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/signup/` | Register a new user | Not required |
| POST | `/login/` | Authenticate user and generate JWT | Not required |

### Profile Management

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| GET | `/profile/me` | Retrieve authenticated user's profile | Required |
| PATCH | `/profile/update` | Update authenticated user's profile | Required |

*Note: Endpoint paths depend on the router prefixes and paths configured in the application.*

## 🔐 Authentication Workflow

The application uses JWT-based authentication.

1. A user registers by submitting their account details.
2. The backend validates the registration data and checks for existing accounts.
3. The password is hashed using Bcrypt and stored in PostgreSQL.
4. The user submits their login credentials.
5. The backend verifies the password against the stored hash.
6. A JWT access token is generated using PyJWT.
7. The client sends the token with subsequent protected requests.

Example authorization header:

```http
Authorization: Bearer <access_token>
```

8. `OAuth2PasswordBearer` extracts the token from the request.
9. The `get_token_data()` dependency validates and decodes the JWT.
10. The `get_user_data()` dependency retrieves the authenticated user from PostgreSQL.
11. The protected endpoint receives the authenticated user object.

## 🧪 API Documentation and Testing

FastAPI automatically generates interactive API documentation.

Once the application is running, access:

**Swagger UI**

```text
http://127.0.0.1:8000/docs
```

**ReDoc**

```text
http://127.0.0.1:8000/redoc
```

Use Swagger UI to:

- Register a new user.
- Log in and obtain an access token.
- Authorize requests using the Bearer token.
- Test protected profile endpoints.
- Verify invalid and expired token handling.

## 🔒 Security Considerations

- Passwords are never stored in plain text.
- Bcrypt is used for password hashing.
- JWTs are signed using a secret key.
- Token expiration is validated during decoding.
- Protected endpoints require valid Bearer tokens.
- Sensitive configuration values are stored in environment variables.
- Password hashes and other sensitive credentials are excluded from public profile responses.

## 🎯 Learning Objectives

This project was developed to gain practical experience with:

- Building REST APIs using FastAPI.
- Designing relational database models using SQLModel.
- Performing asynchronous PostgreSQL operations.
- Validating API requests and responses using Pydantic.
- Implementing password hashing and verification.
- Understanding JWT structure, generation, and validation.
- Using FastAPI dependency injection for authentication.
- Implementing protected endpoints.
- Managing user profiles through authenticated requests.

---

**SkillBridge**  
*Building secure authentication workflows with FastAPI and PostgreSQL.*