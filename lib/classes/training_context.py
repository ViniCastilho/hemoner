from pydantic import BaseModel
from lib.types.json import JavaScriptObjectType
from lib.classes.ner_training_data import NERTrainingData
from lib.enums.entity_label import EntityLabel

class TrainingContext(BaseModel):
	path: str
	file_examples: list[JavaScriptObjectType] = []
	parsed_examples: list[NERTrainingData] = []
	label_dictionary: dict[EntityLabel, list[str]] = {}
	format_histogram: dict[str, int] = {}
#class: