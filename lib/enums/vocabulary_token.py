from enum import Enum

class VocabularyToken(Enum):
	SMALL_NUMBER = '<small_number/>' # 0 <= abs(x) <= 1
	NUMBER = '<number/>' # 1 < abs(x) <= 100
	LARGE_NUMBER = '<large_number/>' # 100 < abs(x)
#class: