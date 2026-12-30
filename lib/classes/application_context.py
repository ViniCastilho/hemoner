from pydantic import BaseModel, ConfigDict

from spacy.language import Language
from lib.classes.formatted_document import FormattedDocument
from lib.classes.anonymizer_context import AnonymizerContext

class ApplicationContext(BaseModel):
	model_config = ConfigDict(arbitrary_types_allowed=True)

	current_document: FormattedDocument
	model_path: str
	allow_path: str
	input_path: str
	output_path: str
	nlp: Language
	anonymizer: AnonymizerContext
	number_exemptions: set[str] = set()
#class: