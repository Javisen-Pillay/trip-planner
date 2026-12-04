from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.trip import Trip


class TripRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, trip: Trip) -> Trip:
        self.db.add(trip)

        try:
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise

        self.db.refresh(trip)
        return trip

    def get_all(
        self,
        user_id: int,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Trip]:
        statement = (
            select(Trip)
            .where(Trip.user_id == user_id)
            .order_by(Trip.created_at.desc(), Trip.id.desc())
            .offset(skip)
            .limit(limit)
        )

        return list(self.db.scalars(statement).all())

    def get_by_id(
        self,
        trip_id: int,
        user_id: int,
    ) -> Trip | None:
        statement = select(Trip).where(
            Trip.id == trip_id,
            Trip.user_id == user_id,
        )

        return self.db.scalars(statement).first()

    def update(self, trip: Trip) -> Trip:
        try:
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise

        self.db.refresh(trip)
        return trip

    def delete(self, trip: Trip) -> None:
        self.db.delete(trip)

        try:
            self.db.commit()
        except Exception:
            self.db.rollback()
            raise
