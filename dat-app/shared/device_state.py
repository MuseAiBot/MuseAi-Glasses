from dataclasses import dataclass


@dataclass(frozen=True)
class DeviceState:
    connected: bool
    battery_percent: int | None = None
    charging: bool = False
    capture_allowed: bool = False
