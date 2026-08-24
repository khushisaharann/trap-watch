import logging
from typing import Any

logger = logging.getLogger(__name__)


def start_webserver(args: dict[str, Any]) -> None:
    """
    Main entry point for webserver mode
    """
    from trapwatch.trapwatch import TrapWatch

    trapwatch = TrapWatch(args=args)
    trapwatch.start_api_server()
