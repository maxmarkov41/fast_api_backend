import json
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
    prefix="/products",
    tags=["Products"] # will help us organize better in swagger documentation\
    # https://fastapi.tiangolo.com/reference/apirouter/?h=api#fastapi.APIRouter--example
)

# with open('.data/db.json','r') as f:
global data
data = json.load(open('data/db.json','r'))

def refresh(data):
    with open('data/db.json','w') as f: # very inefficient, will become slower and slower as the data becomes larger
        json.dump(data,f,indent=4)
    data = json.load(open('data/db.json','r')) # refreshing the data
    return data

class Product(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category_id: Optional[str] = None

@router.get("")
def get_products():
    return [{"id": k, **v} for k, v in data['products'].items()]

@router.get("/{id}")
def get_product(id: str):
    if id not in data['products']:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"id": id, **data['products'][id]}

@router.post("")
def create_product(product: Product):
    if product.category_id not in data['categories'] and data['categories']:
        raise HTTPException(status_code=400, detail="Invalid Category ID")    
    product_data = product.model_dump()
    product_ctr = data['product_ctr']
    data['products'][str(product_ctr+1)] = product_data
    response = {"id": str(product_ctr+1) , **product_data}
    data['product_ctr'] += 1
    refresh(data)
    return response


@router.put("/{id}")
def get_product(id: str, product_update: Product):
    if id not in data['products']:
        raise HTTPException(status_code=404, detail="Product not found")
    update_data = product_update.model_dump(exclude_unset=True) # exclude_unset means that the fields that missed in the payload are ignored
    data['products'][id].update(update_data)
    refresh(data)
    return {"id": id, **data['products'][id]}

@router.delete('/{id}')
def del_product(id: str):
    if id not in data['products']:
        raise HTTPException(status_code=404, detail="Product not found")
    re_data =  data['products'][id]
    del data['products'][id]
    refresh(data)
    return {"id":id, **re_data}


