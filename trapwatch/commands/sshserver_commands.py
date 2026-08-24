import logging
from typing import Any

logger = logging.getLogger(__name__)


def start_sshserver(args: dict[str, Any]) -> None:
    """
    Main entry point for SSH server mode
    """
    from trapwatch.trapwatch import TrapWatch

    trapwatch = TrapWatch(args=args)
    trapwatch.start_ssh_honeypot()
