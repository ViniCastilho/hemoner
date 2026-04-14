from pydantic import BaseModel
from lib.types.ner_entity import NEREntityType

class NERTrainingData(BaseModel):
    value: str
    entities: list[NEREntityType]
#class