from abc import ABC, abstractmethod
from typing import Any
from DOMEN.Model.polution import Polution


#interface 
class IPolutionDataParser(ABC):
    
    @abstractmethod
    def parse(self, raw_data: Any) -> Polution:
        pass