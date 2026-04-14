from lib.enums.entity_label import EntityLabel
from typing import NamedTuple

class NEREntityType(NamedTuple):
    start: int
    end: int
    label: EntityLabel
#class: