from fastapi import APIRouter, Depends
from typing import List
from app.infrastructure.schemas.collection_schemas import (
    CollectionCreateRequest, CollectionUpdateRequest, CollectionResponse, CollectionTitleRequest,
)
from app.infrastructure.http.dependencies import (
    get_current_user_id, get_create_col_uc, get_update_col_uc,
    get_delete_col_uc, get_cols_uc, get_col_by_id_uc, get_collection_repo,
)

router = APIRouter(prefix="/collections", tags=["Collections"])

@router.post("", response_model=CollectionResponse, status_code=201)
def create_collection(body: CollectionCreateRequest, uid=Depends(get_current_user_id), uc=Depends(get_create_col_uc)):
    return uc.execute(user_id=uid, **body.model_dump())

@router.get("", response_model=List[CollectionResponse])
def get_collections(uid=Depends(get_current_user_id), uc=Depends(get_cols_uc)):
    return uc.execute(user_id=uid)

@router.get("/{collection_id}", response_model=CollectionResponse)
def get_collection(collection_id: int, uid=Depends(get_current_user_id), uc=Depends(get_col_by_id_uc)):
    return uc.execute(collection_id=collection_id, user_id=uid)

@router.put("/{collection_id}", response_model=CollectionResponse)
def update_collection(collection_id: int, body: CollectionUpdateRequest, uid=Depends(get_current_user_id), uc=Depends(get_update_col_uc)):
    return uc.execute(collection_id=collection_id, user_id=uid, **body.model_dump(exclude_none=True))

@router.delete("/{collection_id}", status_code=204)
def delete_collection(collection_id: int, uid=Depends(get_current_user_id), uc=Depends(get_delete_col_uc)):
    uc.execute(collection_id=collection_id, user_id=uid)

@router.post("/{collection_id}/titles")
def add_title(collection_id: int, body: CollectionTitleRequest, uid=Depends(get_current_user_id), repo=Depends(get_collection_repo)):
    repo.add_title(collection_id=collection_id, title_id=body.title_id)
    return {"message": "Título agregado a la colección."}

@router.delete("/{collection_id}/titles/{title_id}")
def remove_title(collection_id: int, title_id: int, uid=Depends(get_current_user_id), repo=Depends(get_collection_repo)):
    repo.remove_title(collection_id=collection_id, title_id=title_id)
    return {"message": "Título eliminado de la colección."}
