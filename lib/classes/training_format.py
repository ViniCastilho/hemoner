from pydantic import BaseModel
from lib.classes.placeholder_value import PlaceholderValue

class TrainingFormat(BaseModel):
    source_laboratory: str
    placeholder_format: str
    placeholder_values: list[PlaceholderValue]
#class: