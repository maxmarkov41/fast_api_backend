import json
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel


router = APIRouter(
    prefix="/cart",
    tags=["Cart"] # will help us organize better in swagger documentation\
    # https://fastapi.tiangolo.com/reference/apirouter/?h=api#fastapi.APIRouter--example
)

class ConstCart(BaseModel):
        qty: int

global data
data = json.load(open('data/db.json','r'))

def refresh(data):
    with open('data/db.json','w') as f: # very inefficient, will become slower and slower as the data becomes larger
        json.dump(data,f,indent=4)
    data = json.load(open('data/db.json','r')) # refreshing the data
    return data

@router.get("")
def get_cart():
    return data['cart']

@router.post("/add/{id}")
def add_cart(id:str, addition: ConstCart):
    if id not in data['products']:
        raise HTTPException(status_code=404, detail="Product not found")
    elif data['cart'].get(id,0):
        data['cart'][id] += addition.qty
    else:
        data['cart'][id] = addition.qty
    refresh(data)
    return data['cart']

@router.delete("/remove/{id}")
def rm_cart(id:str, remove: ConstCart):
    if id not in data['products'] and id not in data['cart']:
        raise HTTPException(status_code=404, detail="Product not found")
    elif data['cart'][id] >= remove.qty and remove.qty > 0:
        data['cart'][id] -= remove.qty
    else:
        del data['cart'][id]
    refresh(data)
    return data['cart']
    