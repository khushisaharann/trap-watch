import logging
from typing import Any

logger = logging.getLogger(__name__)


def start_main(args: dict[str, Any]) -> None:
    """
    Main entry point for Trap Watch.
    """
    from trapwatch.trapwatch import TrapWatch

    trapwatch = TrapWatch(args=args)
    trapwatch.start()
