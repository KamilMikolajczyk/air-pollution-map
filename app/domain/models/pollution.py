from dataclasses import dataclass, field, InitVar
from typing import Optional
from datetime import datetime
from .air_components import AIRComponents

@dataclass
class Pollution:
    
    lon:float
    lat:float
    aqi:int
    raw_timestamp:InitVar[int]
    
    details_components:AIRComponents
    
    city:Optional[any]= field(default=None)
    date_processed: datetime = field(init=False)
    #Po co timestamp ? 
    
    def __post_init__(self, raw_timestamp:int):
        if self.details_components is None:
            raise ValueError("The Air Components cannot be obtained for the specyfic ")
        try:
            self.date_processed = datetime.fromtimestamp(raw_timestamp)
        except (ValueError, OverflowError) as e:
            print(f"Incorrect format of time {e}. UstawThe current time is asigned to data sample...")
            self.date_processed = datetime.now()