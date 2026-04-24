from lib.enums.entity_label import EntityLabel
from lib.enums.simple_label import SimpleLabel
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

def determine_number_vocabulary(x: int | float) -> VocabularyToken:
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
	EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_POINT: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_MIN: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_MAX: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
		VocabularyToken.LARGE_NUMBER,
	],
	EntityLabel.RELATIVE_VALUE: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
	EntityLabel.RELATIVE_REFERENCE_INTERVAL_POINT: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
	EntityLabel.RELATIVE_REFERENCE_INTERVAL_MIN: [
		VocabularyToken.SMALL_NUMBER,
		VocabularyToken.NUMBER,
	],
	EntityLabel.RELATIVE_REFERENCE_INTERVAL_MAX: [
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
	#if:
#def:

label_simplifying: dict[EntityLabel, SimpleLabel] = {
	EntityLabel.BLANK_VALUE:                               SimpleLabel.VALUE,
	EntityLabel.ABSOLUTE_VALUE:                            SimpleLabel.VALUE,
	EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_POINT:         SimpleLabel.REFERENCE_INTERVAL,
	EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_MIN:           SimpleLabel.REFERENCE_INTERVAL,
	EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_MAX:           SimpleLabel.REFERENCE_INTERVAL,
	EntityLabel.RELATIVE_VALUE:                            SimpleLabel.VALUE,
	EntityLabel.RELATIVE_REFERENCE_INTERVAL_POINT:         SimpleLabel.REFERENCE_INTERVAL,
	EntityLabel.RELATIVE_REFERENCE_INTERVAL_MIN:           SimpleLabel.REFERENCE_INTERVAL,
	EntityLabel.RELATIVE_REFERENCE_INTERVAL_MAX:           SimpleLabel.REFERENCE_INTERVAL,
	EntityLabel.UNIT_OF_MEASURE:                           SimpleLabel.UNIT_OF_MEASURE,
	EntityLabel.MAGNITUDE_MULTIPLIER:                      SimpleLabel.MAGNITUDE_MULTIPLIER,
	EntityLabel.ERYTHROCYTES:                              SimpleLabel.ANALYTE,
	EntityLabel.HEMOGLOBIN:                                SimpleLabel.ANALYTE,
	EntityLabel.HEMATOCRIT:                                SimpleLabel.ANALYTE,
	EntityLabel.MEAN_CORPUSCULAR_VOLUME:                   SimpleLabel.ANALYTE,
	EntityLabel.MEAN_CORPUSCULAR_HEMOGLOBIN:               SimpleLabel.ANALYTE,
	EntityLabel.MEAN_CORPUSCULAR_HEMOGLOBIN_CONCENTRATION: SimpleLabel.ANALYTE,
	EntityLabel.RED_CELL_DISTRIBUTION_WIDTH:               SimpleLabel.ANALYTE,
	EntityLabel.LEUKOCYTES:                                SimpleLabel.ANALYTE,
	EntityLabel.NEUTROPHILS:                               SimpleLabel.ANALYTE,
	EntityLabel.MYELOCYTES:                                SimpleLabel.ANALYTE,
	EntityLabel.PROMYELOCYTES:                             SimpleLabel.ANALYTE,
	EntityLabel.METAMYELOCYTES:                            SimpleLabel.ANALYTE,
	EntityLabel.BAND_NEUTROPHILS:                          SimpleLabel.ANALYTE,
	EntityLabel.SEGMENTED_NEUTROPHILS:                     SimpleLabel.ANALYTE,
	EntityLabel.EOSINOPHILS:                               SimpleLabel.ANALYTE,
	EntityLabel.BASOPHILS:                                 SimpleLabel.ANALYTE,
	EntityLabel.LYMPHOCYTES:                               SimpleLabel.ANALYTE,
	EntityLabel.ATYPICAL_LYMPHOCYTES:                      SimpleLabel.ANALYTE,
	EntityLabel.MONOCYTES:                                 SimpleLabel.ANALYTE,
	EntityLabel.PLASMOCYTES:                               SimpleLabel.ANALYTE,
	EntityLabel.PLATELETS:                                 SimpleLabel.ANALYTE,
	EntityLabel.MEAN_PLATELET_VOLUME:                      SimpleLabel.ANALYTE,
	EntityLabel.OTHER_CELLS:                               SimpleLabel.ANALYTE,
}

def is_interval_degenerate(label: EntityLabel) -> bool:
	return label == EntityLabel.ABSOLUTE_REFERENCE_INTERVAL_POINT or label == EntityLabel.RELATIVE_REFERENCE_INTERVAL_POINT
#def: