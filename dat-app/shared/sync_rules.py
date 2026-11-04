from device_state import DeviceState


def may_sync(state: DeviceState, minimum_battery: int = 15) -> bool:
    if not state.connected or not state.capture_allowed:
        return False
    return state.charging or state.battery_percent is None or state.battery_percent >= minimum_battery
