class MissingArguementError(Exception):
    def __init__(self, arguement_name:str):
        super().__init__(f"Missing required argument {arguement_name}")
        self.arguement_name = arguement_name
    def __repr__(self):
        return f"<MissingArgumentError(argument_name={self.argument_name!r})>"


class InvalidArguementError(Exception):
    def __init__(self, arguement_name:str):
        super().__init__(f"Invalid argument {arguement_name}")
        self.arguement_name = arguement_name
    def __repr__(self):
        return f"<InvalidArgumentError(argument_name={self.argument_name!r})>"