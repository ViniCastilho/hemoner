from pydantic import BaseModel
from lib.enums.entity_label import EntityLabel
from lib.enums.vocabulary_token import VocabularyToken

class LabelTokenVariation(BaseModel):
	label: EntityLabel
	tokens: list[VocabularyToken]
#class