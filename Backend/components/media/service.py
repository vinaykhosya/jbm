import base64
from io import BytesIO
from fastapi import UploadFile
from components.media.client import minio_client
from configs.config import settings
from core.exception_handler import CustomException
from typing import Optional
import uuid
from mimetypes import guess_type


class MinioUploader():
    def __init__(self):
        self.client =minio_client
        self.bucket_name = 'babymemoir'
        if not self.client.bucket_exists(self.bucket_name):
            self.client.make_bucket(self.bucket_name)

    async def upload(self, object_name: str, data: bytes, content_type: str) -> str:
        file_stream = BytesIO(data)
        self.client.put_object(
            bucket_name=self.bucket_name,
            object_name=object_name,
            data=file_stream,
            length=len(data),
            content_type=content_type,
        )
        return f"{self.bucket_name}/{object_name}"


    async def upload_from_file(self, file: UploadFile, folder_path: Optional[str] = None) -> str:
        file_data = await file.read()
        filename = file.filename or str(uuid.uuid4())
        object_name = f"{folder_path.rstrip('/')}/{filename}" if folder_path else filename
        return await self.upload(object_name, file_data, file.content_type)

    async def upload_from_base64(self, file: str, folder_path: Optional[str] = None, filename: Optional[str] = None) -> str:
        decoded_data = base64.b64decode(file)
        filename = filename or f"{uuid.uuid4()}"
        guessed_type, _ = guess_type(filename)
        content_type = guessed_type or "application/octet-stream"
        object_name = f"{folder_path.rstrip('/')}/{filename}" if folder_path else filename
        return await self.upload(object_name, decoded_data, content_type)



    async def delete(self, object_name: str) -> None:
        self.client.remove_object(self.bucket_name, object_name)

    async def get_url(self, object_name: str) -> str:
        try:
            self.client.stat_object(self.bucket_name, object_name)
        except  FileNotFoundError:
            return None

        return self.client.presigned_get_object(self.bucket_name, object_name)
