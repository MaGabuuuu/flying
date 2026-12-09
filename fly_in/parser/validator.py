from pydantic import BaseModel, field_validator, Field
from enum import Enum


class ZoneType(str, Enum):
    NORMAL = "normal"
    BLOQUED = "blocked"
    RESTRICTED = "restricted"
    PRIORITY = "priority"


class ZoneRole(str, Enum):
    START = "start_hub"
    END = "end_hub"
    REGULAR = "hub"


class ZoneMetadata(BaseModel):
    zone: ZoneType = ZoneType.NORMAL
    color: str | None = None
    max_drones: int = Field(default=1, gt=0)


class Zone(BaseModel):
    name: str
    x: int
    y: int
    role: ZoneRole = ZoneRole.REGULAR
    metadata: ZoneMetadata

    @property
    def is_start(self) -> bool:
        return self.role == ZoneRole.START

    @property
    def is_end(self) -> bool:
        return self.role == ZoneRole.END


class Connection(BaseModel):
    zone_a: str
    zone_b: str
    max_link_capacity: int = Field(default=1, gt=0)

    @property
    def key(self) -> frozenset[str]:
        """Identificador no dirigido para evitar duplicados A-B y B-A."""
        return frozenset({self.zone_a, self.zone_b})


class NetworkMap(BaseModel):
    nb_drones: int = Field(gt=0)
    zones: dict[str, Zone]
    connections: list[Connection]
    start_zone: str  # Obligatorio: nunca None
    end_zone: str  # Obligatorio: nunca None
    adjacency: dict[str, list[str]] = {}

    def get_neighbors(self, zone_name: str) -> list[str]:
        """Retorna las zonas conectadas transitables."""
        return self.adjacency.get(zone_name, [])

    def get_zone(self, name: str) -> Zone:
        return self.zones[name]

    def get_capacity(self, zone_a: str, zone_b: str) -> None:#int:
        """Obtiene la capacidad de enlace entre dos zonas."""
        # Consulta rápida de max_link_capacity
        ...
