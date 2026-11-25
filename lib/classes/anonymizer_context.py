from presidio_analyzer.nlp_engine import NlpEngine, NlpEngineProvider
from presidio_analyzer import AnalyzerEngine, RecognizerRegistry
from presidio_analyzer import PatternRecognizer, Pattern
from presidio_anonymizer.entities import RecognizerResult
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer import OperatorConfig
from typing import cast, Any
from pydantic import BaseModel, ConfigDict

class AnonymizerContext(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    nlp_models: list[dict[str, Any]]
    nlp_config: dict[str, Any]
    nlp_provider: NlpEngineProvider
    nlp_engine: NlpEngine
    anon_operators: dict[str, OperatorConfig]
    allow_list: list[str]
    analyzer: AnalyzerEngine
    anonymizer: AnonymizerEngine

    def anonymize_text(self, lang: str, data: str, score: float | None = None) -> str:
        return self.anonymizer.anonymize(
            analyzer_results=cast(
                list[RecognizerResult],
                self.analyzer.analyze(
                    text=data,
                    language=lang,
                    allow_list=self.allow_list,
                    score_threshold=score,
                ),
            ),
            text=data,
            operators=self.anon_operators,
        ).text
    #def:
#class: