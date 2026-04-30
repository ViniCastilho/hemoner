from pydantic import BaseModel

from lib.classes.formatted_document import FormattedDocument

class ApplicationContext(BaseModel):
	current_document: FormattedDocument | None = None
	model_path: str
	allow_path: str
	input_path: str
	output_path: str
#class: