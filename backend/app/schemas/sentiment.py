from typing import List
from pydantic import BaseModel, Field


class TextRequest(BaseModel):
    text: str = Field(..., min_length=1, example="I love this product, the service is amazing!")


class BatchTextRequest(BaseModel):
    comments: List[str] = Field(
        ...,
        min_items=1,
        example=[
            "The app is very useful and smooth.",
            "Worst customer support ever.",
            "Delivery was okay, nothing special."
        ]
    )
