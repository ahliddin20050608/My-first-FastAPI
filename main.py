from fastapi import FastAPI, Path, Query
from typing import Annotated
from pydantic import BaseModel
app = FastAPI()
# Task 1
@app.get("/students/{student_id}")
async def get_student(
    student_id: Annotated[int, Path(ge=1)],
    course: Annotated[str, Query(max_length=10)],
    year: Annotated[int, Query(ge=1990, le=2026)]
):
    return {
        "message": "FastAPI ishga tushdi",
        "student_id": student_id,
        "course": course,
        "year": year
    }


# Task 2
class Orders(BaseModel):
    product_name:str
    quantity:int
    price: int

@app.post('/orders/{order_id}')
async def post_order(
    order_id:Annotated[int, Path(ge=0)],
    order:Orders
    ):
    return {
        "message":"orders keldi!",
        "order_id":order_id,
        "Jami_summa":order.quantity*order.price
        }


# Task 3
class Books(BaseModel):
    title:str
    author:str
    price:int
    
    
@app.post('/books/')
async def post_book(
    discount:Annotated[int, Query(ge=0)],
    book:Books      
    ):
    return {
        "message":"Book keldi!",
        "price":book.price-(book.price*discount)/100
        }
        
# Task 4
class Libraries(BaseModel):
    title:str
    pages:int
    author:str
    
@app.post("/library/{book_id}")
async def post_library(
    book_id:Annotated[int, Path(ge=0)],
    lang:Annotated[str, Query(max_length=3)],
    year:Annotated[int, Query(ge=1990, le=2026)],
    library:Libraries
    ):
    return {
        "book_id":book_id,
        "lang":lang,
        "year":year,
        "title":library.title,
        "pages":library.pages,
        "author":library.author
    }