from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------
# CREATE AUTHOR
# -------------------------
@router.post("/", response_model=schemas.AuthorResponse)
def create_author(author: schemas.AuthorCreate, db: Session = Depends(get_db)):
    existing_author = db.query(models.Author).filter(
        models.Author.email == author.email
    ).first()

    if existing_author:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_author = models.Author(
        name=author.name,
        email=author.email
    )
    db.add(new_author)
    db.commit()
    db.refresh(new_author)
    return new_author


# -------------------------
# GET ALL AUTHORS
# -------------------------
@router.get("/", response_model=list[schemas.AuthorResponse])
def get_authors(db: Session = Depends(get_db)):
    return db.query(models.Author).all()


# -------------------------
# GET AUTHOR BY ID
# -------------------------
@router.get("/{author_id}", response_model=schemas.AuthorResponse)
def get_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(models.Author).filter(
        models.Author.id == author_id
    ).first()

    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    return author


# -------------------------
# UPDATE AUTHOR
# -------------------------
@router.put("/{author_id}", response_model=schemas.AuthorResponse)
def update_author(
    author_id: int,
    updated_author: schemas.AuthorCreate,
    db: Session = Depends(get_db)
):
    author = db.query(models.Author).filter(
        models.Author.id == author_id
    ).first()

    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    author.name = updated_author.name
    author.email = updated_author.email

    db.commit()
    db.refresh(author)
    return author


# -------------------------
# DELETE AUTHOR
# -------------------------
@router.delete("/{author_id}")
def delete_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(models.Author).filter(
        models.Author.id == author_id
    ).first()

    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    db.delete(author)
    db.commit()
    return {"message": "Author deleted successfully"}
# -------------------------
# GET POSTS OF AN AUTHOR
# -------------------------
@router.get("/{author_id}/posts", response_model=list[schemas.PostResponse])
def get_posts_by_author(author_id: int, db: Session = Depends(get_db)):
    author = db.query(models.Author).filter(
        models.Author.id == author_id
    ).first()

    if not author:
        raise HTTPException(status_code=404, detail="Author not found")

    return author.posts
