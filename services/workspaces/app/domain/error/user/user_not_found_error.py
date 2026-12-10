class UserNotFoundError(Exception):
    def __init__(self, parameter: str) -> None:
        self.parameter = parameter

        super().__init__(f"User with email {parameter} not found")