from pydantic import BaseModel
from lib.enums.entity_label import EntityLabel

class PlaceholderValue(BaseModel):
    label: EntityLabel
    raw_values: list[str] = []
    formatted_values: list[str] = []

    def __str__(self):
        return f'{self.label} \'{self.raw_values}\' ({self.formatted_values})'
    #def:
#class: