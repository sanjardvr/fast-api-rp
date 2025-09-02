from fastapi import APIRouter


router = APIRouter(
    prefix="/test",
    tags=["Test Endpoint"],
)

@router.get(
  "/get"  
)
async def test():
    print("It works!")