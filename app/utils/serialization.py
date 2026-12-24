import json
import pickle
import yaml


def load_snapshot(blob):
    # SEEDED: UNSAFE_DESERIALIZATION - pickle.loads on untrusted bytes
    return pickle.loads(blob)


def dump_snapshot(obj):
    return pickle.dumps(obj)


def load_config_yaml(text):
    # SEEDED: UNSAFE_DESERIALIZATION - yaml.load without SafeLoader
    return yaml.load(text)


def load_json(text):
    return json.loads(text)


def calc_expression(expr):
    # SEEDED: CODE_INJECTION - eval on user-provided expression
    return eval(expr)


def run_hook(code):
    # SEEDED: CODE_INJECTION - exec on user-provided code
    namespace = {}
    exec(code, namespace)
    return namespace.get("result")
