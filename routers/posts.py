from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload

import models
import schemas
from database import SessionLocal

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# -------------------------
# CREATE POST
# -------------------------
@router.post("/", response_model=schemas.PostResponse)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):
    author = db.query(models.Author).filter(
        models.Author.id == post.author_id
    ).first()

    if not author:
        raise HTTPException(status_code=400, detail="Author does not exist")

    new_post = models.Post(
        title=post.title,
        content=post.content,
        author_id=post.author_id
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# -------------------------
# GET ALL POSTS (with filter)
# -------------------------
@router.get("/", response_model=list[schemas.PostResponse])
def get_posts(
    author_id: int | None = Query(default=None),
    db: Session = Depends(get_db)
):
    query = db.query(models.Post)

    if author_id:
        query = query.filter(models.Post.author_id == author_id)

    return query.all()


# -------------------------
# GET POST BY ID (JOIN AUTHOR)
# -------------------------
@router.get("/{post_id}")
def get_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).options(
        joinedload(models.Post.author)
    ).filter(models.Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return {
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "author": {
            "name": post.author.name,
            "email": post.author.email
        }
    }


# -------------------------
# UPDATE POST
# -------------------------
@router.put("/{post_id}", response_model=schemas.PostResponse)
def update_post(
    post_id: int,
    updated_post: schemas.PostBase,
    db: Session = Depends(get_db)
):
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    post.title = updated_post.title
    post.content = updated_post.content

    db.commit()
    db.refresh(post)
    return post


# -------------------------
# DELETE POST
# -------------------------
@router.delete("/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post).filter(
        models.Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    db.delete(post)
    db.commit()
    return {"message": "Post deleted successfully"}
