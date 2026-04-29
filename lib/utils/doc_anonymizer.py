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

def create_anonymizer() -> AnonymizerContext:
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
	with open('data/generated/allow_list.json', 'r') as f:
		allow_list = jsonc.loads(f.read())
	#with:
	analyzer = AnalyzerEngine(
		nlp_engine=nlp_engine,
		supported_languages=[model['lang_code'] for model in nlp_models]
	)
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