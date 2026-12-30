from pydantic import BaseModel
from lib.types.json import JavaScriptObject
from lib.classes.ner_training_data import NERTrainingData
from lib.classes.training_entry import TrainingEntry
from lib.enums.entity_label import EntityLabel

class TrainingContext(BaseModel):
	input_path: str
	output_path: str = 'train.spacy'
	file_examples: list[JavaScriptObject] = []
	valid_examples: dict[str, list[TrainingEntry]] = {}
	parsed_examples: list[NERTrainingData] = []
	label_dictionary: dict[EntityLabel, dict[str, int]] = {}
	format_histogram: dict[str, int] = {}
	lab_histogram: dict[str, int] = {}
	negative_examples: list[NERTrainingData] = []
	seen_examples: set[str] = set()
	number_exemptions: set[str] = set()
	
	unit_size: float = 1.0
#class: