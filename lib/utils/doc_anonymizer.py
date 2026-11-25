import jstyleson as jsonc
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_analyzer import AnalyzerEngine, RecognizerRegistry
from presidio_analyzer import PatternRecognizer, Pattern
from presidio_anonymizer.entities import RecognizerResult
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer import OperatorConfig
from typing import cast, Any
from lib.classes.anonymizer_context import AnonymizerContext
from lib.classes.training_context import TrainingContext
from lib.enums.regex import Regex

def create_anonymizer(allow_path: str, score: float = 0.9) -> AnonymizerContext:
	nlp_models: list[dict[str, Any]] = [
		{
			'lang_code': 'pt',
			'model_name': 'pt_core_news_lg',
		},
	]
	nlp_config: dict[str, Any] = {
		'nlp_engine_name': 'spacy',
		'models': nlp_models
	}
	nlp_provider = NlpEngineProvider(nlp_configuration=nlp_config)
	nlp_engine = nlp_provider.create_engine()
	anon_operators = {
		'URL': OperatorConfig('replace', {'new_value': '<url/>'}),
		'PERSON': OperatorConfig('replace', {'new_value': '<person/>'}),
		'LOCATION': OperatorConfig('replace', {'new_value': '<location/>'}),
		'ORGANIZATION': OperatorConfig('replace', {'new_value': '<organization/>'}),
		'EMAIL_ADDRESS': OperatorConfig('replace', {'new_value': '<email_address/>'}),
	}
	allow_list: list[str] = []
	with open(allow_path, 'r') as f: allow_list = jsonc.loads(f.read())
	analyzer = AnalyzerEngine(
		default_score_threshold=score,
		nlp_engine=nlp_engine,
		supported_languages=[model['lang_code'] for model in nlp_models]
	)
	WORD = r"[^\W\d_]+(?:[-'][^\W\d_]+)*"
	INITIAL = r"[^\W\d_]\.?"
	NAME = rf"{WORD}(?:\s+(?:{INITIAL}\s+)?{WORD})+"
	ID_PREFIX = r"(?:[^\s]+\s*/\s*)?[^\s]+\s*[-–—]\s*"

	analyzer.registry.add_recognizer(PatternRecognizer(
    	supported_entity="PERSON",
    	supported_language="pt",
    	patterns=[
			# Dr., Dra., Dr(a)., Sr., Sra., Sr(a).
			Pattern(
				name="titled_person",
				regex=(
					rf"(?i)\b(?:dr|sr)\s*\.?\s*"
					rf"(?:a|\(\s*a\s*\))?\.?\s*:?\s*"
					rf"(?:{ID_PREFIX})?"
					rf"{NAME}"
				),
				score=0.95,
			),

			# Nome.....: name name surname surname
			Pattern(
				name="name_field",
				regex=(
					rf"(?i)(?<=Nome: )"
					rf"{NAME}"
				),
				score=0.95,
			),

			# Paciente: name name surname surname
			Pattern(
				name="patient_field",
				regex=(
					rf"(?i)(?<=Paciente: )"
					rf"{NAME}"
				),
				score=0.95,
			),

			# Paciente name surname (without colon)
			Pattern(
				name="patient_without_colon",
				regex=(
					rf"(?i)(?<=Paciente )"
					rf"{NAME}"
				),
				score=0.90,
			),
		],
	))
	anonymizer = AnonymizerEngine()
	return AnonymizerContext(
		nlp_models=nlp_models,
		nlp_config=nlp_config,
		nlp_provider=nlp_provider,
		nlp_engine=nlp_engine,
		anon_operators=anon_operators,
		allow_list=allow_list,
		analyzer=analyzer,
		anonymizer=anonymizer,
	)
#def: