from fastapi import FastAPI
from database import engine
import models

app = FastAPI(title="Blog API")
from routers import authors

app.include_router(authors.router)
from routers import posts
app.include_router(posts.router)


# Create database tables
models.Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Blog API is running"}
