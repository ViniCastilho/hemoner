import parse
import jstyleson as jsonc

from pathlib import Path
from lib.classes.application_context import ApplicationContext
from lib.types.json import JavaScriptObjectType

def extract_file(ctx: ApplicationContext, path: Path, count: int) -> None:
	print(f'OPENING DOCUMENT {path}')
	ctx.current_document.open(path)
	template_lines = ctx.current_document.placeholder_lines
	formatted_lines = ctx.current_document.formatted_lines
	raw_lines = ctx.current_document.raw_lines
	output_lines: list[JavaScriptObjectType] = []
	file_len = len(ctx.current_document.placeholder_lines)
	for idx, template in enumerate(template_lines):
		ln = template.format(*formatted_lines[idx])
		doc = ctx.nlp(ln)
		doc_spans = sorted(
			doc.spans.get('sc', []),
			key=lambda x: x.start_char
		)
		output: list[dict] = []
		parsed = parse.parse(template, ln)
		parsed_spans = parsed.spans
		for sp in doc_spans:
			match = sp.text
			for key, val in parsed_spans.items():
				if val[0] == sp.start_char and val[1] == sp.end_char:
					match = raw_lines[idx][key]
				elif val[0] > sp.start_char:
					break
				#if:
			#for:
			entry: list = [sp.label_, match,]
			output.append(entry)
		#for:
		if len(output) > 0: output_lines.append(output)
		print(f'{idx}/{file_len}', end='\r')
	#for:
	with open(f'{ctx.output_path}{count}-{path.stem}.json', 'w', encoding='utf-8') as f:
		f.write(jsonc.dumps(output_lines, separators=(',',':'), ensure_ascii=False))
	#with:
#def: