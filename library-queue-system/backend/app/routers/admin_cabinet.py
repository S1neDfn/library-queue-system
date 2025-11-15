from fastapi import APIRouter
from . import tickets

router = APIRouter()

@router.get("/queue")
def admin_view_queue():
    """Адмін бачить всю чергу."""
    return tickets.list_queue()

@router.post("/call-next")
def admin_call_next():
    """Тут потім зробимо логіку 'виклик наступного'."""
    # тимчасово просто повертаємо перший елемент
    queue = tickets.list_queue()
    return {"called": queue[0] if queue else None}
