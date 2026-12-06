
"""Central configuration for Kinetra."""

from dataclasses import dataclass


@dataclass
class KinetraConfig:
    app_name: str = "Kinetra"
    version: str = "0.1.0"
    hosting: str = "local"
    governance: str = "foundation"
    donations_enabled: bool = False
    offline_mode: bool = True


config = KinetraConfig()
  
