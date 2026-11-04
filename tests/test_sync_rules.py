from device_state import DeviceState
from sync_rules import may_sync

def test_sync_requires_connection_and_permission():
    assert not may_sync(DeviceState(False, 90, False, True))
    assert not may_sync(DeviceState(True, 90, False, False))
    assert may_sync(DeviceState(True, 90, False, True))
    assert may_sync(DeviceState(True, 5, True, True))
