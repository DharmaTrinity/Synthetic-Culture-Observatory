#!/usr/bin/env python3
"""Fail closed on common public-repository privacy leaks; never print matched values.

Checks current Git-tracked file bytes, not old remote objects or encoded/hidden
secrets. A pass is a bounded regression guard, not a complete security audit.
"""
import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PATTERNS = {
    "GitHub token": rb"\b(?:ghp_|gho_|ghu_|ghs_|ghr_)[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b",
    "API key resembling an OpenAI key": rb"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{35,}\b",
    "AWS access key ID": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "private key block": rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----",
    "credential in URL": rb"https?://[^\s/:@]{2,}:[^\s/@]{5,}@[^\s/]+",
    "private conversation or Library link": rb"https?://chatgpt\.com/(?:c/|share/|library\?file_id=)",
    "private project repository link": rb"https?://(?:github\.com|raw\.githubusercontent\.com)/(?:luraevim|ligethazy)/(?:DPIA|Possible-Universe)(?:[\s/?#\"')]|$)",
}
COMPILED = {name: re.compile(pattern, re.I if 'link' in name else 0) for name, pattern in PATTERNS.items()}

def find_candidates(data):
    return [name for name, pattern in COMPILED.items() if pattern.search(data)]

def self_test():
    samples = [
        (b'ghp_' + b'X'*36, 'GitHub token'),
        (b'sk-proj-' + b'X'*48, 'API key resembling an OpenAI key'),
        (b'AKIA' + b'Z'*16, 'AWS access key ID'),
        (b'-----BEGIN ' + b'PRIVATE KEY-----', 'private key block'),
        (b'https://example:' + b'dummy-password@example.invalid/', 'credential in URL'),
        (b'https://chatgpt.com/' + b'c/example', 'private conversation or Library link'),
        (b'https://github.com/' + b'luraevim/' + b'DPIA/', 'private project repository link'),
    ]
    for value, kind in samples:
        assert kind in find_candidates(value), kind
    assert not find_candidates(b'Public research on synthetic culture; SHA256 deadbeef')
    print('OK: 7 synthetic positive cases and negative control')

def forbidden_attachment(path):
    n=path.name.lower()
    return n==".env" or (n.startswith(".env.") and n!=".env.example") or n.endswith((".pem",".key",".p12",".pfx",".zip",".bundle",".tar.gz",".tgz",".7z",".rar"))

def check_owner_metadata():
    # Inspect the checked-out branch ancestry, not old GitHub PR/cache refs.
    raw=subprocess.check_output(["git","-C",str(ROOT),"log","HEAD","--format=%an%x00%ae%x00%cn%x00%ce"],text=True)
    for row in raw.splitlines():
        an,ae,cn,ce=row.split("\0")
        for name,email in ((an,ae),(cn,ce)):
            if re.search(r"\b(?:jakob|dharma)\b",name,re.I) and not email.lower().endswith(("@users.noreply.github.com","@github.com")):
                raise ValueError("Project-author identity uses a non-noreply address; review Git privacy before publication")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if args.self_test: self_test()
    raw=subprocess.check_output(['git','-C',str(ROOT),'ls-files','-z'])
    paths=[pathlib.Path(p.decode('utf-8')) for p in raw.split(b'\0') if p]
    errors=[]
    for rel in paths:
        p=ROOT/rel
        if p.is_symlink() or not p.is_file() or ROOT not in p.resolve().parents:
            errors.append((rel,'unsafe or missing tracked file')); continue
        if forbidden_attachment(rel):errors.append((rel,"unreviewed archive or credential-designated attachment")); continue
        for candidate in find_candidates(p.read_bytes()): errors.append((rel,candidate))
    try: check_owner_metadata()
    except (ValueError, subprocess.SubprocessError): errors.append(("branch history", "project author/committer email privacy check failed"))
    if errors:
        for path, kind in errors: print(f'REVIEW REQUIRED: {path} — {kind}',file=sys.stderr)
        return 1
    print(f'OK: {len(paths)} tracked files, no high-confidence credential/private-link pattern; project-author email check passed')
    return 0

if __name__=='__main__': sys.exit(main())
