#!/usr/bin/env python3
"""Offline workspace scaffolding and structural evidence checks. Apache-2.0."""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

if __package__:
    from .goal import EXECUTION, MODES, load_goal, render_goal, validate_goal
else:
    from goal import EXECUTION, MODES, load_goal, render_goal, validate_goal

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'templates' / 'project'
MAX_LEDGER_BYTES = 1_000_000


def init_workspace(target: Path) -> None:
    """Create a new workspace; never merge with existing contents."""
    if target.exists() or target.is_symlink():
        raise ValueError('destination already exists')
    shutil.copytree(TEMPLATE, target)


def local_ref(root: Path, ref: object) -> bool:
    """Allow only existing regular files inside the workspace, without symlinks."""
    if not isinstance(ref, str) or not ref.strip() or '\\' in ref or '\x00' in ref:
        return False
    p = Path(ref)
    if p.is_absolute() or '..' in p.parts or ':' in ref or not p.parts:
        return False
    current = root
    try:
        for part in p.parts:
            current = current / part
            if current.is_symlink():
                return False
        return current.is_file() and current.resolve().is_relative_to(root.resolve())
    except (OSError, RuntimeError, ValueError):
        return False


def nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def unique_object(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("non-finite JSON constant")


def check_workspace(root: Path, ready: bool = False) -> list[str]:
    """Return errors. References and schema are checked, not their truth."""
    if not root.is_dir() or root.is_symlink():
        return ['workspace must be a real directory']
    for name in ('README.md', 'brief.md', 'requirements.md', 'architecture.md',
                 'security.md', 'plan.md', 'service-guide.md', 'operations.md',
                 'review.md', 'evidence.json'):
        if not local_ref(root, name):
            return [f'missing or unsafe workspace file: {name}']
    try:
        with (root / 'evidence.json').open('rb') as stream:
            raw = stream.read(MAX_LEDGER_BYTES + 1)
        if len(raw) > MAX_LEDGER_BYTES:
            return ['evidence.json exceeds size limit']
        data = json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)
    except (OSError, ValueError, RecursionError):
        return ['cannot read valid evidence.json']
    if not isinstance(data, dict):
        return ['ledger must be an object']
    errors = []
    if type(data.get('schema_version')) is not int or data['schema_version'] != 1:
        errors.append('schema_version must be 1')
    if not nonempty(data.get('project')):
        errors.append('project must be a non-empty string')
    state = data.get('state')
    if state not in ('draft', 'reviewable'):
        errors.append('state must be draft or reviewable')
    if ready and state != 'reviewable':
        errors.append('ready check requires reviewable state')
    review = data.get('review_ref')
    if review is not None and not local_ref(root, review):
        errors.append('review_ref must name an existing local file')
    if ready and not local_ref(root, review):
        errors.append('ready check requires a review reference')
    requirements = data.get('requirements')
    if not isinstance(requirements, list) or not requirements:
        return errors + ['requirements must be a non-empty array']
    seen = set()
    for index, req in enumerate(requirements):
        prefix = f'requirements[{index}]'
        if not isinstance(req, dict):
            errors.append(f'{prefix}: expected object')
            continue
        ident = req.get('id')
        if not isinstance(ident, str) or not re.fullmatch(r'REQ-[0-9]{3,}', ident):
            errors.append(f'{prefix}: invalid requirement id')
        elif ident in seen:
            errors.append(f'{prefix}: duplicate requirement id')
        else:
            seen.add(ident)
        if not nonempty(req.get('criterion')):
            errors.append(f'{prefix}: criterion required')
        status = req.get('status')
        if status not in ('planned', 'verified', 'failed', 'blocked'):
            errors.append(f'{prefix}: invalid status')
        if ready and status != 'verified':
            errors.append(f'{prefix}: ready check requires verified status')
        evidence = req.get('evidence')
        if not isinstance(evidence, list):
            errors.append(f'{prefix}: evidence must be an array')
            continue
        if status == 'verified' and not evidence:
            errors.append(f'{prefix}: verified status requires evidence')
        for j, item in enumerate(evidence):
            ep = f'{prefix}.evidence[{j}]'
            if not isinstance(item, dict):
                errors.append(f'{ep}: expected object')
                continue
            for field in ('command', 'expected', 'observed', 'environment', 'revision'):
                if not nonempty(item.get(field)):
                    errors.append(f'{ep}: {field} required')
            if not local_ref(root, item.get('ref')):
                errors.append(f'{ep}: missing or unsafe evidence reference')
            if item.get('result') not in ('pass', 'fail', 'skipped'):
                errors.append(f'{ep}: invalid result')
            if status == 'verified' and item.get('result') != 'pass':
                errors.append(f'{ep}: verified status requires passing evidence')
    return errors


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('init', help='create a new workspace').add_argument('workspace', type=Path)
    check = sub.add_parser('check', help='validate evidence structure, offline')
    check.add_argument('workspace', type=Path)
    check.add_argument('--ready', action='store_true', help='require reviewable state and verified evidence')
    goal = sub.add_parser('goal', help='render a goal packet for an existing coding agent')
    goal.add_argument('objective', nargs='?', help='desired outcome in plain language')
    goal.add_argument('--input', type=Path, help='optional JSON goal file instead of a positional objective')
    goal.add_argument('--repository', action='append', help='candidate repository path; repeat as needed')
    goal.add_argument('--mode', choices=MODES, help='requested workflow mode; risk can require escalation')
    goal.add_argument('--execution', choices=EXECUTION, help='plan first or request scoped local edits')
    args = parser.parse_args(argv)
    try:
        if args.command == 'goal':
            if (args.objective is None) == (args.input is None):
                raise ValueError('provide exactly one objective or --input')
            data = load_goal(args.input) if args.input else {'objective': args.objective}
            if args.repository is not None:
                data['repositories'] = args.repository
            if args.mode is not None:
                data['mode'] = args.mode
            if args.execution is not None:
                data['execution'] = args.execution
            print(render_goal(validate_goal(data), ROOT), end='')
            return 0
        if args.command == 'init':
            init_workspace(args.workspace)
            print('Created draft workspace. Review and fill in the templates.')
            return 0
        errors = check_workspace(args.workspace, args.ready)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 1
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print('Structural check passed. Evidence authenticity and human approval are not verified.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
