from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_analyzer import AnalyzerEngine
from presidio_analyzer import PatternRecognizer, Pattern
from presidio_anonymizer.entities import RecognizerResult
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer import OperatorConfig
from typing import cast, Any

from lib.enums.regex import Regex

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

analyzer = AnalyzerEngine(
	nlp_engine=nlp_engine,
	supported_languages=[model['lang_code'] for model in nlp_models]
)
anon_operators = {
	'URL': OperatorConfig('replace', {'new_value': '<url/>'}),
    'PERSON': OperatorConfig('replace', {'new_value': '<person/>'}),
	'LOCATION': OperatorConfig('replace', {'new_value': '<location/>'}),
	'ORGANIZATION': OperatorConfig('replace', {'new_value': '<organization/>'}),
	'EMAIL_ADDRESS': OperatorConfig('replace', {'new_value': '<email_address/>'}),
}

anonymizer = AnonymizerEngine()

def anonymize_text(lang: str, data: str) -> str:
	return anonymizer.anonymize(
		analyzer_results=cast(list[RecognizerResult], analyzer.analyze(text=data, language=lang)),
		text=data,
		operators=anon_operators,
	).text
#def: