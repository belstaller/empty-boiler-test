"""Users router — HTTP controller for user resources.

Pattern:
  1. Validate HTTP input (Pydantic schema).
  2. Map to application DTO.
  3. Call use case.
  4. Map output DTO to HTTP response schema.
  5. Return response with appropriate status code.

No business logic lives here.
"""

from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, HTTPException, status

from src.application.dtos.user_dtos import CreateUserInputDTO, GetUserInputDTO
from src.application.use_cases.create_user import CreateUserUseCase
from src.application.use_cases.get_user import GetUserUseCase
from src.application.use_cases.list_users import ListUsersInputDTO, ListUsersUseCase
from src.domain.exceptions import DuplicateEntityError, EntityNotFoundError, InvalidValueError
from src.interfaces.api.dependencies.use_cases import (
    get_create_user_use_case,
    get_list_users_use_case,
    get_user_use_case,
)
from src.interfaces.api.schemas.user_schemas import CreateUserRequest, UserResponse

router = APIRouter(prefix="/users", tags=["users"])


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
async def create_user(
    body: CreateUserRequest,
    use_case: CreateUserUseCase = Depends(get_create_user_use_case),
) -> UserResponse:
    try:
        result = await use_case.execute(
            CreateUserInputDTO(
                username=body.username,
                email=body.email,
                password=body.password,
            )
        )
    except DuplicateEntityError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except InvalidValueError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    return UserResponse(**result.__dict__)


@router.get(
    "/",
    response_model=list[UserResponse],
    summary="List all users",
)
async def list_users(
    limit: int = 100,
    offset: int = 0,
    use_case: ListUsersUseCase = Depends(get_list_users_use_case),
) -> list[UserResponse]:
    results = await use_case.execute(ListUsersInputDTO(limit=limit, offset=offset))
    return [UserResponse(**r.__dict__) for r in results]


@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get a user by ID",
)
async def get_user(
    user_id: uuid.UUID,
    use_case: GetUserUseCase = Depends(get_user_use_case),
) -> UserResponse:
    try:
        result = await use_case.execute(GetUserInputDTO(user_id=user_id))
    except EntityNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    return UserResponse(**result.__dict__)
