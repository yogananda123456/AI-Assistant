from sqlalchemy.orm import Session

from app.repositories.ticket_repository import TicketRepository


class TicketService:
    @staticmethod
    def create_ticket(db: Session, ticket):
        return TicketRepository.create(
            db,
            ticket.model_dump()
        )

    @staticmethod
    def get_all_tickets(db: Session):
        return TicketRepository.get_all(db)

    @staticmethod
    def get_ticket(db: Session, ticket_id: int):
        return TicketRepository.get_by_id(
            db,
            ticket_id
        )
