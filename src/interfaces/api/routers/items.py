"""Items router — HTTP controller for item resources."""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, HTTPException, status

from src.application.dtos.item_dtos import (
    CreateItemInputDTO,
    DeleteItemInputDTO,
    GetItemInputDTO,
    ListItemsByOwnerInputDTO,
)
from src.application.use_cases.create_item import CreateItemUseCase
from src.application.use_cases.delete_item import DeleteItemUseCase
from src.application.use_cases.get_item import GetItemUseCase
from src.application.use_cases.list_items import ListItemsByOwnerUseCase
from src.domain.exceptions import AuthorizationError, EntityNotFoundError, InvalidValueError
from src.interfaces.api.dependencies.use_cases import (
    get_create_item_use_case,
    get_delete_item_use_case,
    get_item_use_case,
    get_list_items_use_case,
)
from src.interfaces.api.schemas.item_schemas import CreateItemRequest, ItemResponse
from src.interfaces.api.schemas.common_schemas import MessageResponse

router = APIRouter(prefix="/items", tags=["items"])


@router.post(
    "/",
    response_model=ItemResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new item",
)
async def create_item(
    body: CreateItemRequest,
    owner_id: uuid.UUID,  # In production this would come from a JWT dependency
    use_case: CreateItemUseCase = Depends(get_create_item_use_case),
) -> ItemResponse:
    try:
        result = await use_case.execute(
            CreateItemInputDTO(
                owner_id=owner_id,
                title=body.title,
                description=body.description,
            )
        )
    except EntityNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except InvalidValueError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    return ItemResponse(**result.__dict__)


@router.get(
    "/{item_id}",
    response_model=ItemResponse,
    summary="Get an item by ID",
)
async def get_item(
    item_id: uuid.UUID,
    use_case: GetItemUseCase = Depends(get_item_use_case),
) -> ItemResponse:
    try:
        result = await use_case.execute(GetItemInputDTO(item_id=item_id))
    except EntityNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    return ItemResponse(**result.__dict__)


@router.get(
    "/",
    response_model=list[ItemResponse],
    summary="List items by owner",
)
async def list_items(
    owner_id: uuid.UUID,
    limit: int = 100,
    offset: int = 0,
    use_case: ListItemsByOwnerUseCase = Depends(get_list_items_use_case),
) -> list[ItemResponse]:
    results = await use_case.execute(
        ListItemsByOwnerInputDTO(owner_id=owner_id, limit=limit, offset=offset)
    )
    return [ItemResponse(**r.__dict__) for r in results]


@router.delete(
    "/{item_id}",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete an item",
)
async def delete_item(
    item_id: uuid.UUID,
    requester_id: uuid.UUID,  # In production this would come from a JWT dependency
    use_case: DeleteItemUseCase = Depends(get_delete_item_use_case),
) -> MessageResponse:
    try:
        await use_case.execute(DeleteItemInputDTO(item_id=item_id, requester_id=requester_id))
    except EntityNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except AuthorizationError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc

    return MessageResponse(message="Item deleted successfully.")
