# locators/smart_locator.py
from dataclasses import dataclass
from typing import List

@dataclass
class SmartLocator:
    key: str
    primary: str
    fallbacks: List[str]
    purpose: str
