# # # from fastapi import FastAPI, status, HTTPException, Depends
# # # from .database import get_db
# # # from .routes.user import create_user, UserCreate
# # # # from datetime import datetime
# # # # from typing import List, Optional, Dict
# # # import logging
# # # from .database import engine
# # # from .models.base import Base
# # # from .routes.user import router as user_router
# # from fastapi import FastAPI
# # from .routes.user import router as user_route

# # # app.include_router(user_router)

# # # logger = logging.getLogger(__name__)

# # # Base.metadata.create_all(bind=engine)

# # app = FastAPI(
# #     title = "PayIt App",
# #     version = "0.0.1",
# #     description = "market place..."
# #     )

# # app.include_router(user_router)

# # @app.get("/")
# # def home():
# #     return {
# #         "status": "success",
# #         "message": "Hello world"
# #     }

# # @app.post("/users/create", status_code=status.HTTP_201_CREATED)
# # def create_user_endpoint(user: UserCreate, db=Depends(get_db)):
# #     try:
# #         new_user = create_user(user, db)
# #         return {
# #             "status": "success",
# #             "data": new_user
# #         }
# #     except HTTPException as e:
# #         logger.error(f"Error creating user: {e}")
# #         raise e
    
# # app/main.py
# from fastapi import FastAPI
# from .routes.product import router as product_router


# from .routes.user import router as user_router

# app = FastAPI(
#     title="PayIt API",
#     version="0.0.1",
#     description="Marketplace for farmers and buyers"
# )


# app.include_router(user_router)
# app.include_router(product_router)

# @app.get("/")
# def home():
#     return {"status": "success", "message": "PayIt API is running!"}

# @app.get("/health")
# def health():
#     return {"status": "healthy"}

# app/main.py
from fastapi import FastAPI
from .routes.user import router as user_router
from .routes.product import router as product_router
from .models.base import Base
from .database import engine
import time

app = FastAPI(
    title="PayIt API",
    version="1.0.0",
    description="Marketplace for farmers and buyers"
)

# CRITICAL FIX: Create tables on startup with retry
@app.on_event("startup")
def create_tables():
    retry_count = 0
    max_retries = 10
    while retry_count < max_retries:
        try:
            print("Creating database tables...")
            Base.metadata.create_all(bind=engine)
            print("Tables created successfully!")
            break
        except Exception as e:
            retry_count += 1
            print(f"Database not ready, retry {retry_count}/{max_retries}... ({e})")
            time.sleep(3)
    else:
        raise Exception("Could not connect to database after several attempts")

app.include_router(user_router)
app.include_router(product_router)

@app.get("/")
def home():
    return {"status": "success", "message": "PayIt API is running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}