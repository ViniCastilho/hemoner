from lib.enums.entity_label import EntityLabel
from lib.enums.vocabulary_token import VocabularyToken
from lib.classes.label_token_iteration import LabelTokenVariation

entity_labels: set[str] = set()
for label in EntityLabel:
	entity_labels.add(label.value)
#for:

vocabulary_tokens: set[str] = set()
for token in VocabularyToken:
	vocabulary_tokens.add(token.value)
#for:

def determine_number_token(x: int | float) -> VocabularyToken:
	x = abs(x)
	if x <= 1:
		return VocabularyToken.SMALL_NUMBER
	elif x <= 100:
		return VocabularyToken.NUMBER
	else:
		return VocabularyToken.LARGE_NUMBER
	#if:
#def:

label_token_collection: dict[EntityLabel, list[VocabularyToken]] = {
	EntityLabel.ABSOLUTE_VALUE: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.ABSOLUTE_REFERENCE_VALUE: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.ABSOLUTE_REFERENCE_VALUE_BEGIN: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.ABSOLUTE_REFERENCE_VALUE_END: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.RELATIVE_VALUE: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
	EntityLabel.RELATIVE_REFERENCE_VALUE: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
	EntityLabel.RELATIVE_REFERENCE_VALUE_BEGIN: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
	EntityLabel.RELATIVE_REFERENCE_VALUE_END: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
}

def get_label_token_collection(label: EntityLabel) -> LabelTokenVariation | None:
	if label in label_token_collection:
		return LabelTokenVariation(
			label = label,
			tokens = label_token_collection[label],
		)
	else:
		return None
	#if:
#def: