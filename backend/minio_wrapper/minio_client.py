from minio import Minio
from minio.error import S3Error
import requests
from datetime import timedelta
import math

from log import BASE_LOG
from config import *

MB_SIZE_IN_BYTES = 1024 * 1024
GB_SIZE_IN_BYTES = 1024 * 1024 * 1024
MAX_PARTS = 10000
MIN_PART_SIZE = 5 * MB_SIZE_IN_BYTES

BUCKET_NAME = "ski-club"

log = BASE_LOG.getChild(__name__)

minio_client = Minio(
    MINIO_URL,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY,
    secure=PRODUCTION
)

log.info(f"MinIO client initialized. {MINIO_URL}")

def get_presigned_upload_link(object_name):
    """Generates a pre-signed URL for uploading a file to MinIO.

    Args:
        bucket_name (str): The name of the bucket.
        object_name (str): The name of the object.
    Returns:
        str: The pre-signed URL for uploading the file.
    """
    try:
        presigned_url = minio_client.presigned_put_object(BUCKET_NAME, object_name, expires=timedelta(hours=2))
    except S3Error as e:
        log.error(f"Failed to generate pre-signed URL: {e}")
        raise e
    
    return presigned_url

def get_presigned_download_link(object_name):
    """Gets a pre-signed URL for downloading a file from MinIO.

    Args:
        object_name (str): The name of the object.
    """

    try:
        presigned_url = minio_client.presigned_get_object(BUCKET_NAME, object_name, expires=timedelta(hours=2))
    except S3Error as e:
        log.error(f"Failed to generate pre-signed URL: {e}")
        raise e
    
    return presigned_url

def delete_object(object_name):
    """Deletes an object from MinIO.

    Args:
        object_name (str): The name of the object.
    """
    try:
        minio_client.remove_object(BUCKET_NAME, object_name)
    except S3Error as e:
        log.error(f"Failed to delete object: {e}")
        raise e