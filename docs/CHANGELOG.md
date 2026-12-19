# Changelog

## Phase 3 – quality update

- Added the refined class diagram (`docs/diagrams/`, draw.io source, PNG and SVG) and the Phase 2 name mapping in ARCHITECTURE.md.
- Renamed the permit state enumeration `PermitState` to `PermitStatus` to match the Phase 2 diagrams.
- Split `AppController` (about 400 lines) into the session loop and four role-screen classes in `parking/controllers/screens/`.
- Added docstrings, type hints on the traced public signatures, and cleaned all flake8 warnings.
- Added 12 role-screen console tests (64 tests in total, 95 % statement coverage).
- Added `docs/MANUAL_TEST_TABLE.md` with 14 scenarios, 7 console screenshots and the generator `tests/manual_table_generator.py`.

## Phase 3 – final version

- Split the business rules of ParkingSystem into seven services (vehicle, permit, zone, visitor, gate, fine, identity). ParkingSystem is still the control class from our Phase 2 class diagram.
- Admin-only screens are checked by role, and drivers only see their own queue positions.
- Added closure notices for drivers, gate exit during a closure, occupancy service outage and recovery (IT menu), and a My Vehicles screen.
- Visitor requests are checked again at approval time (zone and new closures).
- Plate and region matching ignores case and spaces. Dates, numbers and yes/no answers are validated, and wrong input asks again.
- Approvals are locked so two approvals at the same moment can't pass the permit limit.
- Data is saved to JSON safely (written to a temporary file first, then replaced).
- 33 new tests were added to the 19 original ones (52 in total).
