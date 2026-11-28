import re


class Regex:
    @staticmethod
    def is_match(pattern: str, text: str) -> bool:
        try:
            match = re.match(pattern, text)
            return match is not None and match.end() == len(text)
        except re.error:
            return False

    @staticmethod
    def match(pattern: str, text: str) -> re.Match[str] | None:
        try:
            return re.match(pattern, text)
        except re.error:
            raise
