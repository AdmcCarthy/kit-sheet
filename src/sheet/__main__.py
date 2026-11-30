"""Runs the command line as python -m, without the launcher some computers block."""

from . import main

raise SystemExit(main())
