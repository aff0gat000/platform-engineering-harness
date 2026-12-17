"""Fictional local status service; no network access or credentials."""
import json


def status() -> dict:
    return {'status': 'ok'}


if __name__ == '__main__':
    print(json.dumps(status()))
