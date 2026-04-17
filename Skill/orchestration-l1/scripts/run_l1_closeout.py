from __future__ import annotations

"""Thin L1 one-key close-out wrapper over the shared close-out backend.

The shared backend auto-generates the critique report, runs the gate,
builds the handoff packet, and performs the post-write bundle scan.
"""

from pathlib import Path
import sys


def main() -> int:
    here = Path(__file__).resolve()
    validator_dir = here.parents[2] / "orchestration-artifact-validator" / "scripts"
    validator_dir_str = str(validator_dir)
    if validator_dir_str not in sys.path:
        sys.path.insert(0, validator_dir_str)
    import run_role_closeout

    argv = ["--role", "L1", *sys.argv[1:]]
    sys.argv = [sys.argv[0], *argv]
    return run_role_closeout.main()


if __name__ == "__main__":
    raise SystemExit(main())
