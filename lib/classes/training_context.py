from pydantic import BaseModel
from lib.types.json import JavaScriptObjectType
from lib.classes.ner_training_data import NERTrainingData
from lib.enums.entity_label import EntityLabel

class TrainingContext(BaseModel):
	input_path: str
	output_path: str = 'train.spacy'
	file_examples: list[JavaScriptObjectType] = []
	parsed_examples: list[NERTrainingData] = []
	label_dictionary: dict[EntityLabel, list[str]] = {}
	format_histogram: dict[str, int] = {}
	lab_histogram: dict[str, int] = {}
	unit_size: float = 1
#class: