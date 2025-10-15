from typing import Any, Optional, Union
from fastapi.encoders import jsonable_encoder
def response_model(
    data: Union[Any, list[Any], None]=[],
    message: str="",
    status: str = "success",
    meta_data : dict =None
) -> dict:
    
    
    return {
        "data": data if isinstance(data, list) else [data] if data is not None else [],
        "status": status,
        "message": message,
        "meta_data":meta_data
    }
