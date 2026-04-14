from pydantic import BaseModel
from lib.enums.entity_label import EntityLabel

class PlaceholderValue(BaseModel):
    label: EntityLabel
    raw_value: str | None = None
    formatted_value: str | None = None

    def __str__(self):
        return f'{self.label} \'{self.raw_value}\' ({self.formatted_value})'
    #def:
#class: