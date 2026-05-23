class Calculator:
    @staticmethod
    def run(expr: str) -> str:
        try:
            return str(eval(expr, {"__builtins__": None}, {}))
        except Exception as e:
            return f"Error: {str(e)}"