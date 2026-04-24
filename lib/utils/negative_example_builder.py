'''
HEURISTIC BREAKING STRATEGIES:

___: HARD NEGATIVES
H01. {0} is not ANALYTE
H02. missing VALUE, POINT, MINIMUM, MAXIMUM labels

___: SOFT NEGATIVES
S01. incorrect label order of MAXIMUM, MINIMUM for reference interval
S02. incorrect label order of POINT, MINIMUM for reference interval
S03. incorrect label order of MINIMUM, POINT for reference interval
S04. incorrect label order of POINT, MAXIMUM for reference interval
S05. incorrect label order of MAXIMUM, POINT for reference interval
S06. UNIT comes after any except VALUE, POINT, MAXIMUM
'''

