from fastapi import APIRouter

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"]
)


@router.get("/")
def get_tickets():
    return {
        "message": "List of support tickets (Coming Soon)"
    }


@router.post("/")
def create_ticket():
    return {
        "message": "Create support ticket (Coming Soon)"
    }