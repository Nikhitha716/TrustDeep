from utils.logging_utils import configure_logging


def test_configure_logging_runs_without_error() -> None:
    """A simple smoke test for the logging configuration utility."""
    configure_logging(log_dir="outputs/logs", level="INFO")
