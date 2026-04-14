import math

def calculator (expression : str) -> str: 

    """
    Mathematical expressions evaluate karta hai.
    Example : "2 + 2" , "sqrt(16)" , "15 * 8 / 3"
    """

    try:
        allowed = {
            "sqrt": math.sqrt,
            "pow": math.pow,
            "abs": abs,
            "round": round,
            "pi": math.pi,
            "e": math.e,
            "sin": math.sin,
            "cos": math.cos,
            "log": math.log,
        }

        result = eval (expression, {"__builtins__" : {}} , allowed)
        return f"✅ Result: {expression} = {result}"
    except Exception as ex:
        return f"❌ Calculator Error: {str(ex)}"