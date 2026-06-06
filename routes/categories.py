import json
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
    prefix="/categories",
    tags=["Categories"] # will help us organize better in swagger documentation\
    # https://fastapi.tiangolo.com/reference/apirouter/?h=api#fastapi.APIRouter--example
)

global data
data = json.load(open('data/db.json','r'))

def refresh(data):
    with open('data/db.json','w') as f: # very inefficient, will become slower and slower as the data becomes larger
        json.dump(data,f,indent=4)
    data = json.load(open('data/db.json','r')) # refreshing the data
    return data

class Category(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None

@router.get("")
def get_cat():
    return [{"id": k, **v} for k, v in data['categories'].items()]

@router.post("")
def create_category(category: Category):
    cat_data = category.model_dump()
    category_ctr = data['category_ctr']
    data['categories'][str(category_ctr+1)] = cat_data
    response = {"id": str(category_ctr+1) , **cat_data}
    data['category_ctr'] += 1
    refresh(data)
    return response
