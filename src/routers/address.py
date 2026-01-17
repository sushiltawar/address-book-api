from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from src.conn.database import get_db
from src.schemas.address import AddressCreate, AddressResponse, AddressUpdate
from src.services.address_service import AddressService
from src.setup import LOGGER

router = APIRouter(prefix="/addresses", tags=["Addresses"])
service = AddressService()


@router.post(
    "/",
    response_model=AddressResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_address(
    payload: AddressCreate,
    db: Session = Depends(get_db),
) -> AddressResponse:
    """
    Create a new address.

    :param payload: Address creation payload
    :param db: Database session
    :return: Created address
    :raises HTTPException: 500 on database failure
    """
    LOGGER.info("Create address request received")

    try:
        address = service.create_address(db, payload)
        LOGGER.info("Address created successfully with ID=%s", address.id)
        return address
    except SQLAlchemyError as exc:
        LOGGER.error("Failed to create address: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create address",
        )


@router.get(
    "/{address_id}",
    response_model=AddressResponse,
)
def get_address_by_id(
    address_id: int,
    db: Session = Depends(get_db),
) -> AddressResponse:
    """
    Fetch an address by its ID.

    :param address_id: Address primary key
    :param db: Database session
    :return: Address record
    :raises HTTPException: 404 if not found
    :raises HTTPException: 500 on database failure
    """
    LOGGER.info("Fetching address with ID=%s", address_id)

    try:
        address = service.get_by_id(db, address_id)
        if not address:
            LOGGER.warning("Address not found with ID=%s", address_id)
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Address not found",
            )
        return address
    except SQLAlchemyError as exc:
        LOGGER.error("Failed to fetch address ID=%s: %s", address_id, exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch address",
        )


@router.get(
    "/",
    response_model=List[AddressResponse],
)
def get_all_addresses(
    db: Session = Depends(get_db),
) -> List[AddressResponse]:
    """
    Fetch all addresses.

    :param db: Database session
    :return: List of addresses
    :raises HTTPException: 500 on database failure
    """
    LOGGER.info("Fetching all addresses")

    try:
        return service.get_all_addresses(db)
    except SQLAlchemyError as exc:
        LOGGER.error("Failed to fetch addresses: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch addresses",
        )


@router.get(
    "/nearby/",
    response_model=List[AddressResponse],
)
def get_nearby_addresses(
    latitude: float,
    longitude: float,
    distance_km: float,
    db: Session = Depends(get_db),
) -> List[AddressResponse]:
    """
    Retrieve addresses within a given distance from coordinates.

    :param latitude: Source latitude
    :param longitude: Source longitude
    :param distance_km: Radius in kilometers
    :param db: Database session
    :return: List of nearby addresses
    :raises HTTPException: 400 for invalid distance
    :raises HTTPException: 500 on database failure
    """
    if distance_km <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Distance must be greater than zero",
        )

    LOGGER.info(
        "Fetching nearby addresses | lat=%s lon=%s distance=%s km",
        latitude,
        longitude,
        distance_km,
    )

    try:
        return service.get_addresses_within_distance(
            db, latitude, longitude, distance_km
        )
    except SQLAlchemyError as exc:
        LOGGER.error("Failed to fetch nearby addresses: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch nearby addresses",
        )


@router.put(
    "/{address_id}",
    response_model=AddressResponse,
)
def update_address(
    address_id: int,
    payload: AddressUpdate,
    db: Session = Depends(get_db),
) -> AddressResponse:
    """
    Update an existing address.

    :param address_id: Address primary key
    :param payload: Updated address payload
    :param db: Database session
    :return: Updated address
    :raises HTTPException: 404 if not found
    :raises HTTPException: 500 on database failure
    """
    LOGGER.info("Updating address with ID=%s", address_id)

    try:
        address = service.update_address(db, address_id, payload)
        if not address:
            LOGGER.warning("Address not found for update ID=%s", address_id)
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Address not found",
            )
        return address
    except SQLAlchemyError as exc:
        LOGGER.error("Failed to update address ID=%s: %s", address_id, exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update address",
        )


@router.delete(
    "/{address_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_address(
    address_id: int,
    db: Session = Depends(get_db),
) -> None:
    """
    Delete an address by its ID.

    :param address_id: Address primary key
    :param db: Database session
    :return: None
    :raises HTTPException: 404 if not found
    :raises HTTPException: 500 on database failure
    """
    LOGGER.info("Deleting address with ID=%s", address_id)

    try:
        deleted = service.delete_address(db, address_id)
        if not deleted:
            LOGGER.warning("Address not found for deletion ID=%s", address_id)
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Address not found",
            )
    except SQLAlchemyError as exc:
        LOGGER.error("Failed to delete address ID=%s: %s", address_id, exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete address",
        )

