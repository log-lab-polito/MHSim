# Changelog

All notable changes to the `mhsim` library are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[semantic versioning](https://semver.org/); while the version is `0.x`, minor releases may
break the public API. Public API changes are checked with `make api-check` against the
previous tag.

## [0.2.0] - unreleased

First release on PyPI.

### Added

- `LineGuidedTraffic` (`mhsim.traffic`): AnyLogic-style look-ahead braking, hard stops on
  the 0.5 s tick grid and odometer-based right of way between line-guided forklifts.
  Enable it with `ForkliftFleet(line_guided_traffic=True)`.
- `NodeJunction` (`mhsim.routing`): in-node connectors, as in AnyLogic network nodes.
- `Router.path_boundaries` and `Router.node_exit_route`; `StorageSlotManager.bay_access`
  (one rack transfer per bay at a time); `LiftProfile.rack_approach_heading_rad`;
  `Forklift.rest_position`; `create_forklift_fleet(home_positions=...)`.
- `mhsim.__version__`, and a `py.typed` marker so type checkers use the inline
  annotations.

### Changed

- Transporter movement follows AnyLogic rules R1–R9 (documented in
  `docs/forklift_rules/`), each confirmed by instrumented probe runs rather than fitted:
  arrival tolerance, release of forklift and item together, takeover of a forklift on its
  way home, rack-transfer timing, lowest-free-shelf storage, straight routes on the
  line-guided controller, and nearest-free-forklift dispatch.
- **Breaking:** the trip home is now a busy wrap-up via
  `ForkliftFleet.release(wrap_up=True)`; `ForkliftFleet.run_post_task_policy` is removed.
  `Forklift.__init__` parameters are reordered.
- **Breaking:** `CyclicPositionLogger` resolves a relative `log_dir` against the current
  working directory instead of the repository root, so an installed package never writes
  inside `site-packages`. Pass an absolute path to pin the location.
- `import mhsim` imports the conveyor and experiment API unconditionally, so a broken
  installation fails loudly instead of silently omitting names.

### Removed

- `mhsim/core_requirements.txt` and `mhsim/anim_requirements.txt`; dependencies are
  declared only in `pyproject.toml` (extras `anim`, `docs`, `dev`).

## [0.1.0] - 2026-08-27

Initial version, not published on PyPI: process blocks, forklift fleet, routing, traffic
control, storage slots, conveyor network, statistics and experiment layer, with the
Griffe API schema in `api/mhsim-0.1.0.json`.

[0.2.0]: https://github.com/log-lab-polito/MHSim/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/log-lab-polito/MHSim/releases/tag/v0.1.0
