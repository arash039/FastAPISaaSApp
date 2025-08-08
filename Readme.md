# FastAPI SaaS Application

A comprehensive FastAPI-based Software as a Service (SaaS) application with user authentication, role-based access control, multi-factor authentication, and third-party login integration.

## Features

- **User Registration & Authentication**: Secure user registration and login with JWT tokens
- **Role-Based Access Control (RBAC)**: Basic and premium user roles with different access levels
- **Multi-Factor Authentication (MFA)**: TOTP-based MFA using pyotp
- **Third-Party Authentication**: GitHub OAuth integration
- **Session Management**: Cookie-based session handling
- **Password Security**: bcrypt hashing for secure password storage
- **Database Integration**: SQLAlchemy ORM with SQLite database
- **Comprehensive Testing**: Unit tests with pytest
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd 4
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose[cryptography] python-multipart email-validator pyotp httpx python-dotenv pytest
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory:
   ```env
   GITHUB_CLIENT_ID=your_github_client_id
   GITHUB_CLIENT_SECRET=your_github_client_secret
   GITHUB_REDIRECT_URI=http://localhost:8000/github/callback
   ```

## Running the Application

1. **Start the development server**:
   ```bash
   uvicorn main:app --reload
   ```

2. **Access the application**:
   - API: http://localhost:8000
   - Interactive API docs (Swagger): http://localhost:8000/docs
   - Alternative API docs (ReDoc): http://localhost:8000/redoc

## API Endpoints

### Authentication
- `POST /register/user` - Register a new basic user
- `POST /register/premium-user` - Register a new premium user
- `POST /token` - Get JWT access token
- `GET /users/me` - Get current user info
- `POST /login` - Session-based login
- `POST /logout` - Session logout

### Role-Based Access
- `GET /welcome/all-users` - Access for all authenticated users
- `GET /welcome/premium-user` - Access only for premium users

### Multi-Factor Authentication
- `POST /user/enable-mfa` - Enable MFA for current user
- `POST /verify-totp` - Verify TOTP code

### GitHub Integration
- `GET /auth/url` - Get GitHub authorization URL
- `GET /github/auth/token` - GitHub OAuth callback
- `GET /home` - Home page (requires GitHub token)

## Usage Examples

### Register a User
```bash
curl -X POST "http://localhost:8000/register/user" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "securepassword123"
  }'
```

### Get Access Token
```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=securepassword123"
```

### Access Protected Endpoint
```bash
curl -X GET "http://localhost:8000/users/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

## Testing

Run the test suite:
```bash
pytest
```

Run specific test files:
```bash
pytest test_main.py
pytest test_security.py
pytest test_db.py
```

## Database Schema

### User Model
- `id`: Primary key (integer)
- `username`: Unique username (string)
- `email`: Unique email address (string)
- `hashed_password`: bcrypt hashed password (string)
- `role`: User role - basic/premium (enum)
- `totp_secret`: TOTP secret for MFA (string, nullable)

### Role Enum
- `basic`: Standard user access
- `premium`: Enhanced user access

## Security Features

1. **Password Hashing**: Uses bcrypt for secure password storage
2. **JWT Tokens**: Stateless authentication with configurable expiration
3. **Email Validation**: Validates email format during registration
4. **Role-Based Authorization**: Different access levels for different user types
5. **TOTP MFA**: Time-based one-time passwords for enhanced security
6. **Session Management**: Secure HTTP-only cookies for session handling

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GITHUB_CLIENT_ID` | GitHub OAuth application client ID | Yes (for GitHub login) |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth application client secret | Yes (for GitHub login) |
| `GITHUB_REDIRECT_URI` | GitHub OAuth redirect URI | Yes (for GitHub login) |

