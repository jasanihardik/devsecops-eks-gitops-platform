from fastapi import APIRouter, HTTPException, status

from app.models.item import Item, ItemCreate

router = APIRouter(prefix="/api/v1/items", tags=["items"])

_ITEMS: dict[int, Item] = {
    1: Item(id=1, name="sample-item", description="Demo item for DevOps portfolio service")
}
_NEXT_ID = 2


@router.get("", response_model=list[Item])
def list_items() -> list[Item]:
    return list(_ITEMS.values())


@router.get("/{item_id}", response_model=Item)
def get_item(item_id: int) -> Item:
    item = _ITEMS.get(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.post("", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(payload: ItemCreate) -> Item:
    global _NEXT_ID
    item = Item(id=_NEXT_ID, **payload.model_dump())
    _ITEMS[_NEXT_ID] = item
    _NEXT_ID += 1
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int) -> None:
    if item_id not in _ITEMS:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    del _ITEMS[item_id]
