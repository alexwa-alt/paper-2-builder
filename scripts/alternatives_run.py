"""Launcher for the Make alternatives job (workflow 9): python scripts/alternatives_run.py --request "$REQUEST" --push.
(A launcher, so the package's own modules, named schema, generate and so on, never shadow the generator folder's.)"""
import sys

from alternatives.run import main

if __name__ == "__main__":
    sys.exit(main())
