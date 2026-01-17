from typing import List, Optional

from sqlalchemy.orm import Session

from src.models.address import Address
from src.schemas.address import AddressCreate, AddressUpdate
from src.services.utils import calculate_distance_km


class AddressService:
    """
    Service layer for managing Address-related business logic.

    This class encapsulates all database operations related to
    address creation, retrieval, update, deletion, and
    distance-based filtering.
    """

    def create_address(self, db: Session, payload: AddressCreate) -> Address:
        """
        Create a new address record.

        :param db: Database session
        :param payload: Address creation payload
        :return: Newly created Address instance
        """
        db_address = Address(**payload.dict())
        db.add(db_address)
        db.commit()
        db.refresh(db_address)
        return db_address

    def get_by_id(self, db: Session, address_id: int) -> Optional[Address]:
        """
        Fetch an address by its unique identifier.

        :param db: Database session
        :param address_id: Address primary key
        :return: Address instance if found, otherwise None
        """
        return (
            db.query(Address)
            .filter(Address.id == address_id)
            .first()
        )

    def get_all_addresses(self, db: Session) -> List[Address]:
        """
        Retrieve all addresses.

        :param db: Database session
        :return: List of Address instances
        """
        return db.query(Address).all()

    def get_addresses_within_distance(
        self,
        db: Session,
        latitude: float,
        longitude: float,
        distance_km: float,
    ) -> List[Address]:
        """
        Retrieve addresses within a given distance from a location.

        Distance is calculated using the Haversine formula.

        :param db: Database session
        :param latitude: Source latitude
        :param longitude: Source longitude
        :param distance_km: Radius in kilometers
        :return: List of addresses within the specified distance
        """
        addresses = db.query(Address).all()
        nearby_addresses: List[Address] = []

        for address in addresses:
            distance = calculate_distance_km(
                latitude,
                longitude,
                address.latitude,
                address.longitude,
            )
            if distance <= distance_km:
                nearby_addresses.append(address)

        return nearby_addresses

    def update_address(
        self,
        db: Session,
        address_id: int,
        payload: AddressUpdate,
    ) -> Optional[Address]:
        """
        Update an existing address.

        :param db: Database session
        :param address_id: Address primary key
        :param payload: Updated address data
        :return: Updated Address instance or None if not found
        """
        db_address = (
            db.query(Address)
            .filter(Address.id == address_id)
            .first()
        )

        if not db_address:
            return None

        update_data = payload.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_address, field, value)

        db.commit()
        db.refresh(db_address)
        return db_address

    def delete_address(self, db: Session, address_id: int) -> bool:
        """
        Delete an address by its ID.

        :param db: Database session
        :param address_id: Address primary key
        :return: True if deleted, False if not found
        """
        db_address = (
            db.query(Address)
            .filter(Address.id == address_id)
            .first()
        )

        if not db_address:
            return False

        db.delete(db_address)
        db.commit()
        return True
