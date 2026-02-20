from enums import Enum
class Domain (str, Enum):
    project = "project"
    prompt = "prompt"
    payload = "payload"

class Operation (str, Enum):
    create = "create"
    read = "read"
    update = "update"
    delete = "delete"
    submit = "submit"