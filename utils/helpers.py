import uuid


class Helpers:

    @staticmethod
    def generate_id():

        return str(uuid.uuid4())