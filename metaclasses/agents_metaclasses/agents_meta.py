from metaclasses.agents_exceptions.agents_exceptions import MissingArguementError, InvalidArguementError


class AgentsMeta(type):
    def __call__(cls, *args, **kwargs):
        # Checking is arguement names are correct or not
    
        arguements = {"name", "instructions", "model", "handsoff", "tools"}
        for key in kwargs.keys():
            if key not in arguements:
                raise InvalidArguementError

        # Checking model and instructions given or not

        required = {"model", "instructions"}
        for key in required:
            if key not in kwargs:
                raise MissingArguementError(key)
        return super().__call__(*args, **kwargs)
    

