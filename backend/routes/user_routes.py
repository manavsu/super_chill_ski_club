from fastapi import APIRouter, HTTPException, Depends, File, Form
from sqlalchemy.orm import Session
from models import User, get_db, DB_Session_Maker, Upload
import logging
from pydantic import BaseModel
from datetime import date
from fastapi_login import LoginManager
import os
from time import sleep
from datetime import timedelta, datetime

from models import get_db
import config
import minio_wrapper
import utils.password_utils as password_utils

log = logging.getLogger(__name__)

router = APIRouter()

login_manager = LoginManager(config.LOGIN_SECRET, token_url="/login")

class UserLoginConstruct(BaseModel):
    email: str
    password: str

class NewUserConstruct(BaseModel):
    email: str
    username: str
    password: str

class UploadFile(BaseModel):
    file:str

class FileUploadComplete(BaseModel):
    object_name: str

class UploadUrl(BaseModel):
    object_name: str
    url: str

def get_object_path(username: str, file_name: str) -> str:
    return f"{username}/{file_name}"

def is_own_object(username: str, object_name: str) -> bool:
    file_name = object_name.rsplit("/", 1)[-1]
    return object_name == get_object_path(username, file_name)

@login_manager.user_loader()
def load_user(email: str):
    db = DB_Session_Maker()
    user = db.query(User).filter(User.email == email).first()
    db.close()
    return user

@router.get("/")
async def home():
    return ":)"

@router.post("/user", status_code=201)
async def add_user(user: NewUserConstruct, db: Session = Depends(get_db)):

    if db.query(User).filter(User.email == user.email).first():
        log.info(f'User with email {user.email} already exists.')
        raise HTTPException(status_code=409, detail=f'User with email {user.email} already exists.')
    
    if db.query(User).filter(User.username == user.username).first():
        log.info(f'User with username {user.username} already exists.')
        raise HTTPException(status_code=409, detail=f'User with username {user.username} already exists.')
    
    password_hash = password_utils.hash_password(user.password)
    new_user = User(email=user.email, password_hash=password_hash, username=user.username)

    db.add(new_user)
    db.commit()
    log.info(f"Created new user {new_user}")

    return {"message": "User created successfully"}


@router.post("/login")
async def login(user: UserLoginConstruct, db: Session = Depends(get_db)):
    email = user.email
    password = user.password

    db_user = db.query(User).filter(User.email == email).first()
    if not db_user:
        log.info(f'User with email {email} not found.')
        raise HTTPException(status_code=404, detail="User not found")

    if not password_utils.check_password(password, db_user.password_hash):
        log.info(f'Invalid password for user {email}.')
        raise HTTPException(status_code=401, detail="Invalid password")
    
    access_token = login_manager.create_access_token(data={"sub": email}, expires=timedelta(days=1))
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/upload")
async def upload_file(file: UploadFile, db: Session = Depends(get_db), user=Depends(login_manager)):
    object_path = get_object_path(user.username, file.file)
    if not is_own_object(user.username, object_path):
        raise HTTPException(status_code=400, detail="Invalid file name")
    upload = db.query(Upload).filter(Upload.object_name == object_path, Upload.user_id == user.id).first()
    if upload:
        log.info(f"Upload {object_path} already exists for user {user.username}")
        raise HTTPException(status_code=409, detail="Upload already exists")
    try:
        url = minio_wrapper.get_presigned_upload_link(object_path)
    except Exception as e:
        log.error(f"Error retrieving upload link: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving upload link")

    log.info(f"Generated upload URL for {object_path}")
    return {"url": url, "object_name": object_path}

@router.post("/upload/complete")
async def upload_complete(file: FileUploadComplete, db: Session = Depends(get_db), user=Depends(login_manager)):
    if not is_own_object(user.username, file.object_name):
        raise HTTPException(status_code=403, detail="Not your upload")
    try:
        upload = Upload(user_id=user.id, object_name=file.object_name, upload_timestamp=datetime.now().strftime("%d-%m-%YT%H:%M:%S"))
        db.add(upload)
        db.commit()
        log.info(f"Upload complete for {file.object_name}")
    except Exception as e:
        log.error(f"Error completing upload: {e}")
        raise HTTPException(status_code=500, detail="Error completing upload")
    
    return {"message": "Upload complete"}

@router.get("/explore", response_model=list[UploadUrl])
async def explore(db: Session = Depends(get_db)):
    try:
        uploads = db.query(Upload).all()
        log.info(f"Retrieved {uploads} uploads")
        upload_urls = [UploadUrl(url=minio_wrapper.get_presigned_download_link(upload.object_name), object_name=upload.object_name) for upload in uploads]
    except Exception as e:
        log.error(f"Error retrieving uploads: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving uploads")
    return upload_urls

@router.delete("/uploads")
async def delete_file(upload: UploadUrl, db: Session = Depends(get_db), user=Depends(login_manager)):
    object_name = upload.object_name
    try:
        matching_upload = db.query(Upload).filter(Upload.object_name == object_name, Upload.user_id == user.id).first()
        log.info(db.query(Upload).filter(Upload.object_name == object_name).first())
        if not matching_upload:
            log.info(f"Upload {object_name} not found for user {user.username}")
            raise HTTPException(status_code=405, detail="Upload not found")
        
        db.delete(matching_upload)
        db.commit()
        minio_wrapper.delete_object(object_name)
        log.info(f"Deleted upload {object_name} for user {user.username}")
    except Exception as e:
        log.error(f"Error deleting upload: {e}")
        raise HTTPException(status_code=500, detail="Error deleting upload")
    
    return {"message": "Upload deleted"}

@router.get("/user/uploads", response_model=list[UploadUrl])
async def user_uploads(db: Session = Depends(get_db), user=Depends(login_manager)):
    try:
        uploads = db.query(Upload).filter(Upload.user_id == user.id).all()
        log.info(f"Retrieved {len(uploads)} uploads for user {user.username}")
        upload_urls = [UploadUrl(url=minio_wrapper.get_presigned_download_link(upload.object_name), object_name=upload.object_name) for upload in uploads]
    except Exception as e:
        log.error(f"Error retrieving user uploads: {e}")
        raise HTTPException(status_code=500, detail="Error retrieving user uploads")
    
    return upload_urls