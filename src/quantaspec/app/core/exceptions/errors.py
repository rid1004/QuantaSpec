class AppError(Exception):
    pass


class NotFoundError(AppError):
    def __init__(self, resource: str, key: str):
        super().__init__(f"'{resource}' not found with key '{key}'")


class ConflictError(AppError):
    def __init__(self, resource: str, key: str):
        super().__init__(f"Conflict with '{resource}' and key '{key}'")

class LLMUnavailableError(AppError):
    pass

class UnauthorizedError(AppError):
    pass


class ForbiddenError(AppError):
    pass