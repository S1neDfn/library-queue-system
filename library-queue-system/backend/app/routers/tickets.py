from fastapi import APIRouter

router = APIRouter()

fake_queue = []

@router.post("/")
def create_ticket():
    number = len(fake_queue) + 1
    fake_queue.append({"number": number, "status": "queued"})
    return {"number": number, "status": "queued"}

@router.get("/")
def list_queue():
    return fake_queue
