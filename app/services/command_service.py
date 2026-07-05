class CommandService:
    def execute(self, command: dict) -> None:
        intent = command.get("intent")

        if intent == "open_app":
            ...
        elif intent == "shut_down":
            ...
        elif intent == "search_web":
            ...