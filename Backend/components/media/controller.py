
from fastapi import APIRouter, UploadFile, Query,Request,Depends
from typing import Optional
from core.exception_handler import CustomException
from utils.response import response_model
from core.container import Container
from dependency_injector.wiring import inject, Provide
from components.media.service import MinioUploader

media_router = APIRouter()


@media_router.post("/upload")
@inject
async def upload_media(request: Request,media_service: MinioUploader=Depends(Provide[Container.minio_service])):
    try:
        content_type = request.headers.get("content-type", "")

        if content_type.startswith("application/json"):
            body = await request.json()
            file = body.get("file")
            filename = body.get("filename")
            folder_path = body.get("folder_path")

            url = await media_service.upload_from_base64(file, folder_path, filename)

        elif content_type.startswith("multipart/form-data"):
            form = await request.form()
            file = form.get("file")
            folder_path = form.get("folder_path")

            url = await media_service.upload_from_file(file, folder_path)
        return response_model(meta={"url":url},message="File Found")
    except Exception as ex:
        raise CustomException(ex)
    
    

@media_router.delete("/delete")
@inject
async def delete_media(object_name: str = Query(...),media_service: MinioUploader=Depends(Provide[Container.minio_service])):
    try:
        await media_service.delete(object_name)
        return 204
    except Exception as ex:
        raise CustomException(ex)


@media_router.get("/get-url")
@inject
async def get_media_url(object_name: str = Query(...),media_service: MinioUploader=Depends(Provide[Container.minio_service])):
    try:
        url = await media_service.get_url(object_name)
        if url :
            return response_model(meta={"url":url},message="File Found")
        return response_model(meta={"url":url},message="File Not Found")
    except Exception as ex:
        raise CustomException(ex)
    