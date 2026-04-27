from pydantic import BaseModel
from lib.classes.placeholder_value import PlaceholderValue

class TrainingEntry(BaseModel):
    laboratory_id: str
    laboratory_name: str
    placeholder_format: str
    placeholder_values: list[PlaceholderValue]
    pattern: str | None = None
#class: