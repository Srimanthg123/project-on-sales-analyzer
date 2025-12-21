class InvalidDataError(Exception):
    """Raised when a sales record is invalid."""
    pass

class FileProcessingError(Exception):
    """Raised when file cannot be processed."""
    pass