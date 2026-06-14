from dataclasses import dataclass, field, InitVar

@dataclass
class AIRComponents:
    
    co: float = field(default=9999.99)
    no: float = field(default=9999.99)
    no2: float = field(default=9999.99)
    o3: float = field(default=9999.99)
    so2: float = field(default=9999.99)
    pm2_5: float = field(default=9999.99)
    pm10: float = field(default=9999.99)
    nh3: float = field(default=9999.99)
