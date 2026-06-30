from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.ticket import TicketCreate, TicketResponse
from app.services.ticket_service import TicketService

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
)


@router.post(
    "/",
    response_model=TicketResponse,
    status_code=201,
)
def create_ticket(
    ticket: TicketCreate,
    db: Session = Depends(get_db),
):
    return TicketService.create_ticket(db, ticket)


@router.get(
    "/",
    response_model=list[TicketResponse],
)
def get_tickets(
    db: Session = Depends(get_db),
):
    return TicketService.get_all_tickets(db)


@router.get(
    "/{ticket_id}",
    response_model=TicketResponse,
)
def get_ticket(
    ticket_id: int,
    db: Session = Depends(get_db),
):
    ticket = TicketService.get_ticket(
        db,
        ticket_id,
    )
    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found",
        )
    return ticket
