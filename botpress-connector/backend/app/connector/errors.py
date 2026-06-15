class ConnectorError(Exception):
    """Base connector exception."""


class ValidationError(ConnectorError):
    """Raised when validation fails."""


class BotpressTimeoutError(ConnectorError):
    """Raised when Botpress does not respond."""


class RateLimitError(ConnectorError):
    """Raised for HTTP 429 responses."""