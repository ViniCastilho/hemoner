from pydantic import BaseModel
from lib.types.ner_entity import NEREntity

class NERTrainingData(BaseModel):
    value: str
    entities: list[NEREntity]
#class: