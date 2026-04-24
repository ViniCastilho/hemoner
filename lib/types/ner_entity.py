from lib.enums.entity_label import EntityLabel
from lib.enums.simple_label import SimpleLabel
from typing import NamedTuple

class NEREntityType(NamedTuple):
    start: int
    end: int
    label: EntityLabel
    simple_label: SimpleLabel
#class: