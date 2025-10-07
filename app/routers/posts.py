from .. import models, schemas, utils, oauth2
from typing import Optional, List
from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from ..database import  get_db
from sqlalchemy import func

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)


# @router.get("/", response_model=List[schemas.Post])
# @router.get("/", response_model=List[schemas.PostOut])
# def get_post(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), limit: int= 10, skip: int = 0):
#     

#     post = db.query(models.Post).limit(limit).offset(skip).all()

#     results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote,
#                                                                            models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).all()

#     # print(results)
#     return results

@router.get("/", response_model=List[schemas.PostWithVotes])
def get_post(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), limit: int= 10, skip: int = 0):

    # cursor.execute(""" SELECT * FROM posts """)
    # post = cursor.fetchall()
    # print(post)

    results = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id, isouter=True
    ).group_by(models.Post.id).limit(limit).offset(skip).all()
    
    # Transform results to flatten structure
    posts_with_votes = []
    for post, vote_count in results:
        post_dict = {
            "id": post.id,
            "title": post.title,
            "content": post.content,
            "published": post.published,
            "created_at": post.created_at,
            "owner_id": post.owner_id,
            "owner": post.owner,
            "votes": vote_count or 0
        }
        posts_with_votes.append(post_dict)
    
    return posts_with_votes

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,
    #                 (post.title, post.content, post.published))
    
    
    # new_post = cursor.fetchone()
    # print(new_post)
    # conn.commit()
    

    new_post = models.Post(owner_id=current_user.id, **post.dict())

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


# @router.get("/{id}", response_model=schemas.PostWithVotes)
# def get_one_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
#     # cursor.execute("""SELECT * FROM posts WHERE id = %s """, (str(id),))

#     # post = cursor.fetchone()

#     # post = db.query(models.Post).filter(models.Post.id == id).first()

#     result = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
#         models.Vote, models.Vote.post_id == models.Post.id, isouter=True
#     ).group_by(models.Post.id).filter(models.Post.id == id).first()

    
#     if not result:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                              detail=f"post with id {id} was not found")
    
#     return result

@router.get("/{id}", response_model=schemas.PostWithVotes)
def get_one_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):

    result = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id, isouter=True
    ).group_by(models.Post.id).filter(models.Post.id == id).first()
   
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                             detail=f"post with id {id} was not found")
   
    post, votes = result
    
    # More explicit approach
    return {
        "id": post.id,
        "title": post.title,
        "content": post.content,
        "created_at": post.created_at,
        "owner_id": post.owner_id,
        "owner": post.owner,
        "votes": votes
    }



@router.put("/{id}", response_model=schemas.Post)
def update_post(id: int, post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute(""" UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING * """,
    #                 (post.title, post.content, post.published, str(id)))
    # post = cursor.fetchone()

    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)

    post_id = post_query.first()

    if post_id == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                             detail=f"Post with th id {id} does not exist")
    
    if post_id.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    
    post_query.update(post.dict(), synchronize_session=False)

    db.commit()
   
    return post_query.first()


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    # cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING * """, (str(id),))
    # post = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()

    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                             detail=f"Post with th id {id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    
    post_query.delete(synchronize_session=False)
    db.commit()
    
    return Response(status_code=status.HTTP_204_NO_CONTENT)
