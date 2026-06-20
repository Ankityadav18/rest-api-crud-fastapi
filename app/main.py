from fastapi import FastAPI, HTTPException, status
from app.models import User, UserCreate

app = FastAPI(
    title="REST API - User Management",
    description="A simple REST API built with FastAPI demonstrating CRUD operations: Create, Read, and Delete users.",
    version="1.0.0",
)

# In-memory database (for demonstration purposes)
users_db: dict[int, User] = {}
next_id: int = 1


@app.get("/")
def root():
    """Root endpoint returning API information."""
    return {
        "message": "Welcome to the REST API!",
        "docs": "/docs",
        "endpoints": {
            "POST /users": "Create a new user",
            "GET /users/{user_id}": "Get a user by ID",
            "DELETE /users/{user_id}": "Delete a user by ID",
        },
    }


@app.post(
    "/users",
    response_model=User,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    description="Creates a new user with the provided name, email, and optional age. Returns the created user with an auto-generated ID.",
    responses={
        201: {"description": "User created successfully"},
        422: {"description": "Validation error - invalid input data"},
    },
)
def create_user(user_data: UserCreate):
    """
    Create a new user.

    - **name** (required): Full name of the user
    - **email** (required): Email address of the user
    - **age** (optional): Age of the user (0-150)

    Returns the created user with a unique ID.
    """
    global next_id
    new_user = User(
        id=next_id,
        name=user_data.name,
        email=user_data.email,
        age=user_data.age,
    )
    users_db[next_id] = new_user
    next_id += 1
    return new_user


@app.get(
    "/users/{user_id}",
    response_model=User,
    summary="Get a user by ID",
    description="Retrieves a user's details by their unique ID.",
    responses={
        200: {"description": "User found and returned successfully"},
        404: {"description": "User not found - the ID does not exist"},
        422: {"description": "Validation error - invalid ID format"},
    },
)
def get_user(user_id: int):
    """
    Get a user by their unique ID.

    - **user_id**: The unique identifier of the user

    Returns the user's details if found.
    """
    user = users_db.get(user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found",
        )
    return user


@app.delete(
    "/users/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a user by ID",
    description="Deletes a user by their unique ID. Returns no content on success.",
    responses={
        204: {"description": "User deleted successfully - no content returned"},
        404: {"description": "User not found - the ID does not exist"},
        422: {"description": "Validation error - invalid ID format"},
    },
)
def delete_user(user_id: int):
    """
    Delete a user by their unique ID.

    - **user_id**: The unique identifier of the user to delete

    Returns HTTP 204 No Content on successful deletion.
    """
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found",
        )
    del users_db[user_id]
    return None