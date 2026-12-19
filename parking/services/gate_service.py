"""FR9: validate entry independently of the gate hardware."""
from parking.models.enums import PermitStatus
from parking.utils.result import Result
from parking.services.base import ServiceBase


class GateService(ServiceBase):
    """FR9: validate entry independently of the gate hardware."""

    def validate_entry(self, permit_id: int, plate: str, region: str, zone_id: str) -> Result:
        now = self._clock.now()
        permit = self.find_permit(permit_id)
        if permit is None:
            return Result.fail("Entry denied: no permit with this ID")
        if permit.is_cancelled():
            return Result.fail("Entry denied: permit is cancelled")
        if not permit.matches_vehicle(plate, region):
            return Result.fail("Entry denied: vehicle does not match the permit")
        if permit.zone_id != zone_id:
            return Result.fail(f"Entry denied: permit is for zone {permit.zone_id}")
        closure = self._active_closure(zone_id, now)
        if closure:
            return Result.fail(f"Entry denied: zone closed ({closure.reason}) until {closure.end}")

        state = permit.get_state(now)
        if state == PermitStatus.UPCOMING:
            return Result.fail("Entry denied: permit is not valid yet")
        if state == PermitStatus.EXPIRED:
            return Result.fail("Entry denied: permit expired")
        return Result.success("Entry approved, barrier opens")
