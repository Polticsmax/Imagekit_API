# FastAPI Image Post Backend

##  Project Overview:

This project is a **production-style backend REST API** built using **FastAPI** and **PostgreSQL**, implementing **secure authentication, authorization, and media management**.

The application allows users to sign up, log in, and manage their own posts with image uploads. Each post is strictly tied to the logged-in user, ensuring that only the owner can create, update, or delete their content. Image handling is managed via **ImageKit**, with proper cleanup to avoid orphan files.

This project is designed to demonstrate **real-world backend engineering practices** and is suitable for learning, interviews, and portfolio showcasing.

---

##  Key Features:

1. **JWT-Based Authentication**
   - Secure user signup and login
   - Password hashing using bcrypt
   - Stateless authentication using JSON Web Tokens (JWT)

2. **Authorization with Ownership Enforcement**
   - Protected routes using JWT
   - Users can update or delete **only their own posts**
   - Unauthorized access is blocked with proper HTTP status codes

3. **Post Management (CRUD Operations)**
   - Create, read, update, and delete posts
   - Each post is linked to a specific user
   - Caption and image can be updated together

4. **Image Upload and Replacement using ImageKit**
   - Upload images while creating posts
   - Replace images during post updates
   - Automatically delete old images from ImageKit when replaced or deleted

5. **Database Integration with SQLAlchemy ORM**
   - PostgreSQL as the relational database
   - SQLAlchemy ORM for model mapping and transactions
   - Clean session handling with FastAPI dependencies

---

## Tech Stack:

- **Backend Framework**: FastAPI  
- **Database**: PostgreSQL  
- **ORM**: SQLAlchemy  
- **Authentication**: JWT (python-jose)  
- **Password Security**: bcrypt (passlib)  
- **Image Storage**: ImageKit  
- **API Documentation**: Swagger UI  

---

## Prerequisites:

Before running the project, ensure you have:

- Python 3.10 or above
- PostgreSQL installed and running
- ImageKit account (for image upload functionality)
- Basic understanding of REST APIs and JWT authentication

---

## Environment Configuration:

Sensitive information is managed using environment variables.

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/imagekit_backend

SECRET_KEY=your_secret_key
ALGORITHM=HS256

IMAGEKIT_PUBLIC_KEY=your_public_key
IMAGEKIT_PRIVATE_KEY=your_private_key
IMAGEKIT_URL_ENDPOINT=https://ik.imagekit.io/your_id


**## 🔐 Security Highlights**

- Passwords are never stored in plain text
- JWT tokens are required for all protected routes
- User identity is derived from the token, not client input
- Ownership checks prevent unauthorized updates or deletions
- External images are cleaned up properly on update or delete

---

## 🎨 Frontend UI (Streamlit)

This project includes a simple frontend built with **Streamlit** to interact with the API.

### 1. Install Dependencies
```bash
uv add streamlit requests
```

### 2. Run the App
Ensure your backend is running in one terminal (`uv run uvicorn app.main:app --reload`), then open a new terminal and run:
```bash
uv run streamlit run streamlit_app.py
```

## 🔍 API Testing & Documentation

FastAPI provides interactive API documentation using **Swagger UI**.

