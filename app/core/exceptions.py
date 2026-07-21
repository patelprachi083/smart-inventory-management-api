class AppException(Exception):
    """
    Base Exception
    """

    def __init__(self, message: str):
        self.message = message


class NotFoundException(AppException):
    pass


class DuplicateException(AppException):
    pass


class UnauthorizedException(AppException):
    pass


class ValidationException(AppException):
    pass