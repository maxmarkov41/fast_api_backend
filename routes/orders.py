import json
from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid

router = APIRouter(
    prefix="/orders",
    tags=["Orders"] # will help us organize better in swagger documentation\
    # https://fastapi.tiangolo.com/reference/apirouter/?h=api#fastapi.APIRouter--example
)

class OrderProduct(BaseModel):
    id: str
    qty: int

class Actual_Order_Prod(BaseModel):
    items: List[OrderProduct]

global data
data = json.load(open('data/db.json','r'))

def refresh(data):
    with open('data/db.json','w') as f: # very inefficient, will become slower and slower as the data becomes larger
        json.dump(data,f,indent=4)
    data = json.load(open('data/db.json','r')) # refreshing the data
    return data

@router.get("")
def get_orders():
    return [{"id": k, **v} for k, v in data['orders'].items()]

@router.get("/{id}")
def get_order(id: str):
    if id not in data['orders']:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"id": id, **data['orders'][id]}

@router.post("")
def make_order(data1: Actual_Order_Prod):
    id = uuid.uuid4().__str__()
    print(id)
    data_dict = dict()
    data_dict[id] = data1.model_dump()
    data_dict[id]['total_amount'] = 0
    for i in data_dict[id]['items']:
        if i['id'] not in data['products']:
            raise HTTPException(status_code=404, detail="Product not found")
        i['subtotal'] = data['products'][i['id']]['price']*i['qty']
        data_dict[id]['total_amount'] += i['subtotal']
        i['name'] = data['products'][i['id']]['name']
    data['orders'].update(data_dict)
    refresh(data)
    return data_dict




