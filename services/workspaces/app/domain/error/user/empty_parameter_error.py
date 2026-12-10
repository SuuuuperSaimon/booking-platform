class EmptyParametersError(Exception):
    def __init__(self, parameters: list[str]) -> None:
        self.parameters = parameters

        for parameter in parameters:
            super().__init__(f"{parameter} cannot be empty")