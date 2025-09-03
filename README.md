# FastAPI Blog Application

A modern blog API built with FastAPI, featuring user authentication, blog post management, and secure JWT token implementation.

## Features

- User authentication with JWT tokens
- Blog post creation, reading, updating, and deletion
- Secure password hashing
- SQLAlchemy ORM integration
- RESTful API design
- OAuth2 implementation
- Database migrations

## Prerequisites

- Python 3.13+
- pip (Python package installer)
- SQL database (SQLite by default)

## Installation

1. Clone the repository:
```bash
git clone <your-repository-url>
cd <repository-name>
```

2. Create a virtual environment:
```bash
python -m venv env
```

3. Activate the virtual environment:
- Windows:
```bash
.\env\Scripts\activate
```
- Unix/MacOS:
```bash
source env/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the root directory with the following variables:
```
SECRET_KEY=your_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Running the Application

1. Start the FastAPI server:
```bash
uvicorn main:app --reload
```

2. Access the API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Docker Deployment

1. Build the Docker image:
```bash
docker build -t fastapi-blog .
```

2. Run the container:
```bash
docker run -d -p 8000:8000 fastapi-blog
```

## API Endpoints

### Authentication
- `POST /login`: User login
- `POST /users/`: Create new user

### Blog Posts
- `GET /blog/`: Get all blog posts
- `POST /blog/`: Create a new blog post
- `GET /blog/{id}`: Get a specific blog post
- `PUT /blog/{id}`: Update a blog post
- `DELETE /blog/{id}`: Delete a blog post

### Users
- `GET /user/`: Get all users
- `GET /user/{id}`: Get a specific user

## Project Structure

```
├── blog/
│   ├── routers/
│   │   ├── authentication.py
│   │   ├── blog.py
│   │   ├── token.py
│   │   └── user.py
│   ├── database.py
│   ├── hashing.py
│   ├── models.py
│   ├── Oauth2.py
│   ├── schemas.py
│   └── token.py
├── main.py
├── requirements.txt
└── Dockerfile
```

## Security

- Passwords are hashed using bcrypt
- JWT tokens for authentication
- OAuth2 with Password Bearer flow
- Token expiration management

## Contributing

Feel free to open issues and submit pull requests for any improvements.

## License

[MIT License](LICENSE)
