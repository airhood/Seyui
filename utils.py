import types

def conditional_render(obj):
    if isinstance(obj, types.FunctionType):
        return obj()
    return obj