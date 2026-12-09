class ValidationError(Exception):
    """Raised when user input is not valid.

    `errors` maps a field name (e.g. "title") to a message shown under that field.
    """

    def __init__(self, errors):
        if isinstance(errors, str):
            errors = {"form": errors}
        self.errors = errors
        super().__init__("; ".join(errors.values()))

    @property
    def message(self):
        return next(iter(self.errors.values()))
