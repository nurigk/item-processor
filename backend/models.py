from pydantic import BaseModel, Field
from typing import List


class Item(BaseModel):
    """
    Use this model when working with complete details of an item.
    """
    name: str = Field(title="name", description="Name of the item")
    quantity: int = Field(description="Quantity of the item")
    unit: str = Field(description="Unit of measurement (e.g., pair, pieces)")
    location: str = Field(description="Location of the item")

class ItemDoc(BaseModel):
    """
    Use this model when you have multiple items that you need to put into the doc
    """
    items: List[Item] = Field(description="a list of items")