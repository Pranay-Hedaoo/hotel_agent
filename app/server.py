from fastapi import FastAPI
from app.hotel_agent import run_hotel_agent
from pydantic import BaseModel

class HotelSearch(BaseModel):
    city: str
    checkin: str
    checkout: str
    adults: int
    children: int
    rooms: int

app = FastAPI()

@app.post("/search_hotels")
def search_hotels(data: HotelSearch):
    try:
        result = run_hotel_agent(
            city=data.city,
            checkin=data.checkin,
            checkout=data.checkout,
            adults=data.adults,
            children=data.children,
            rooms=data.rooms
        )
        return {"status": "success", "message": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}
