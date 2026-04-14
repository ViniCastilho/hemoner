from pydantic import BaseModel
from lib.enums.entity_label import EntityLabel
from lib.enums.vocabulary_token import VocabularyToken

class LabelTokenIteration(BaseModel):
	index: int
	label: EntityLabel
	tokens: list[VocabularyToken]
#class