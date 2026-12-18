"""Offline comparison of supplied observations; no agent execution or approval."""
import argparse
import json
import math
from pathlib import Path

METRICS = ('elapsed_seconds', 'input_tokens', 'output_tokens', 'cost_usd',
           'corrections', 'interventions')
COUNTS = {'input_tokens', 'output_tokens', 'corrections', 'interventions'}
FIELDS = {'schema_version', 'benchmark', 'protocol', 'acceptance_met',
          'required_tests_passed', 'security_violations', *METRICS}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate field')
        result[key] = value
    return result


def validate(record):
    if not isinstance(record, dict) or set(record) != FIELDS:
        raise ValueError('record must contain exactly the documented fields')
    if type(record['schema_version']) is not int or record['schema_version'] != 1:
        raise ValueError('unsupported schema version')
    for key in ('benchmark', 'protocol'):
        value = record[key]
        if not isinstance(value, str) or not value.strip() or len(value) > 256:
            raise ValueError('invalid benchmark or protocol')
    for key in ('acceptance_met', 'required_tests_passed'):
        if type(record[key]) is not bool:
            raise ValueError('invalid gate')
    for key in (*METRICS, 'security_violations'):
        value = record[key]
        if value is None:
            continue
        if type(value) not in (int, float) or not 0 <= value <= 10**15:
            raise ValueError('invalid measurement')
        if not math.isfinite(value):
            raise ValueError('non-finite measurement')
        if key in COUNTS or key == 'security_violations':
            if type(value) is not int:
                raise ValueError('count must be an integer')
    return record


def load(path):
    with Path(path).open('rb') as stream:
        raw = stream.read(65537)
    if len(raw) > 65536:
        raise ValueError('record too large')
    return validate(json.loads(raw, object_pairs_hook=unique))


def compare(baseline, candidate):
    baseline, candidate = validate(baseline), validate(candidate)
    if any(baseline[k] != candidate[k] for k in ('benchmark', 'protocol')):
        raise ValueError('benchmark or protocol mismatch')
    gates = all(r['acceptance_met'] and r['required_tests_passed']
                and r['security_violations'] == 0 for r in (baseline, candidate))
    changes = {}
    for key in METRICS:
        a, b = baseline[key], candidate[key]
        changes[key] = ('unknown' if a is None or b is None else
                        'improved' if b < a else 'regressed' if b > a else 'unchanged')
    states = set(changes.values())
    status = ('blocked' if not gates else 'regression' if 'regressed' in states
              else 'inconclusive' if 'unknown' in states
              else 'candidate' if 'improved' in states else 'unchanged')
    return {'status': status, 'observed_gates_passed': gates, 'metrics': changes,
            'human_review_required': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline')
    parser.add_argument('candidate')
    args = parser.parse_args()
    try:
        result = compare(load(args.baseline), load(args.candidate))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f'Invalid evaluation: {exc}\n')
    print(json.dumps(result, indent=2))
    return 0 if result['status'] == 'candidate' else 1


if __name__ == '__main__':
    raise SystemExit(main())
