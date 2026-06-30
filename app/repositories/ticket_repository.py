from sqlalchemy.orm import Session

from app.database.models import Ticket


class TicketRepository:
    @staticmethod
    def create(db: Session, ticket_data: dict):
        ticket = Ticket(**ticket_data)
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        return ticket

    @staticmethod
    def get_all(db: Session):
        return db.query(Ticket).all()

    @staticmethod
    def get_by_id(db: Session, ticket_id: int):
        return (
            db.query(Ticket)
            .filter(Ticket.id == ticket_id)
            .first()
        )
