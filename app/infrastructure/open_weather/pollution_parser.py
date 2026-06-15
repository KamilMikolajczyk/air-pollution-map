from abc import ABC, abstractmethod
from typing import Any
from app.domain.models.pollution import Pollution


#interface 
class IPollutionDataParser(ABC):
    
    @abstractmethod
    def parse(self, raw_data: Any) -> Pollution:
        pass
