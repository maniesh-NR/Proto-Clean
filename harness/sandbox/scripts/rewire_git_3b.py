#!/usr/bin/env python3
"""S8 STAGE 3b edit (e): re-route every TEST-mode git invocation the
backup script spawns through the _git wrapper. Rewires ONLY the
enumerated command lines (matched by exact current content) — comments,
echo message texts, the wrapper definition itself and the Python
heredocs are untouched."""
import re
import sys

PATH = "/home/z/my-project/download/Proto-Clean/scripts/sandbox_backup.sh"

# The command-line contents (stripped) that carry a git invocation,
# from the pre-3b census. Each is rewired at its FIRST standalone
# `git ` token.
COMMANDS = [
    'if [ "$(git rev-parse --is-inside-work-tree 2>/dev/null || echo false)" != "true" ]; then',
    'if ! git rev-parse --verify HEAD >/dev/null 2>&1; then',
    '_cgd="$(git rev-parse --git-common-dir 2>/dev/null || true)"',
    '_gb_name="$(git config user.name 2>/dev/null || true)"',
    '_gb_email="$(git config user.email 2>/dev/null || true)"',
    'if ! git remote get-url "$PUSH_URL" >/dev/null 2>&1; then',
    'fetch_main()   { git fetch -q origin "+refs/heads/main:$RMAIN" 2>/dev/null || true; }',
    'fetch_branch() { if git fetch -q origin "+refs/heads/*:refs/remotes/origin/*" 2>/dev/null; then FETCH_OK=1; else FETCH_OK=0; fi; }',
    'fetch_main()   { git fetch -q "$PUSH_URL" "+refs/heads/main:$RMAIN" 2>/dev/null || true; }',
    'fetch_branch() { if git fetch -q "$PUSH_URL" "+refs/heads/*:refs/remotes/pcbk/*" 2>/dev/null; then FETCH_OK=1; else FETCH_OK=0; fi; }',
    '_GITDIR="$(git -C "$REPO" rev-parse --absolute-git-dir)"',
    'if git push "$PUSH_URL" main 2>"$_pe"; then',
    'if git push "$PUSH_URL" "$BRANCH" 2>"$_pe"; then',
    'if git rev-parse --verify "$RMAIN" >/dev/null 2>&1; then',
    'AHEAD=$(git rev-list --count "$RMAIN..main" 2>/dev/null || echo 0)',
    'git worktree prune >/dev/null 2>&1 || true   # drop stale registrations',
    "trap 'git -C \"$REPO\" worktree remove --force \"$TMPWT\" >/dev/null 2>&1 || true; rm -rf \"$LOCK\" 2>/dev/null || true' EXIT",
    'if git rev-parse --verify "$RBRANCH" >/dev/null 2>&1; then',
    'if git rev-parse --verify "$BRANCH" >/dev/null 2>&1; then',
    'LOCAL_AHEAD=$(git rev-list --count "$RBRANCH..$BRANCH" 2>/dev/null || echo 0)',
    'elif git rev-parse --verify "$BRANCH" >/dev/null 2>&1; then',
    'git worktree add --quiet --detach "$TMPWT" "$BASE_REF"',
    'git worktree add --quiet --detach "$TMPWT" main',
    'git checkout --quiet --no-track -B "$BRANCH" "${BASE_REF:-main}"',
    'MAIN_HEAD="$(git -C "$REPO" rev-parse --short HEAD)"',
    'MAIN_BRANCH="$(git -C "$REPO" branch --show-current)"',
    'if git rev-parse --verify "$RBRANCH" >/dev/null 2>&1; then',  # _alarms
    '_ahead=$(git rev-list --count "$RBRANCH..$BRANCH" 2>/dev/null || echo 0)',
    'elif git rev-parse --verify "$BRANCH" >/dev/null 2>&1; then',  # _alarms
    'if [ -z "$(git status --porcelain harness)" ]; then',
    'git add -A harness',
    'git add -f harness/sandbox harness/backups',
    'if git grep --cached -q -E "$SECRET_PATTERNS" -- harness; then',
    'git commit -q -m "[sandbox-backup] $MSG" \\',
    'SHA="$(git rev-parse --short HEAD)"',
    'if ! git rev-parse --verify "$RBRANCH" >/dev/null 2>&1; then',
    'elif git merge-base --is-ancestor "$RBRANCH" HEAD 2>/dev/null; then',
    'if ! git merge --no-edit -s ours --no-commit "$RBRANCH" 2>/dev/null; then',
    'git merge --abort 2>/dev/null || true',
    'git add harness/backups/manifest.json',
    'if git grep --cached -q -E "$SECRET_PATTERNS" -- harness; then',  # 3c region
    'git commit --no-edit -q',
    'echo "== backup commit $SHA recorded on $BRANCH (branch tip: $(git rev-parse --short HEAD))"',
]

GIT_TOKEN = re.compile(r"(?<![A-Za-z0-9_.\"'/-])git(?=( -C | ))")


def rewire(line):
    return GIT_TOKEN.sub("_git", line, count=1)


def main():
    with open(PATH, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")
    stripped_map = {}
    for c in COMMANDS:
        stripped_map.setdefault(c.strip(), []).append(c)
    rewired = 0
    seen = set()
    for i, ln in enumerate(lines):
        key = ln.strip()
        if key in stripped_map and key not in seen or (
                key in stripped_map and stripped_map[key]):
            # allow duplicate-content command lines (fetch_main x2,
            # merge --abort x4, git grep x2) — rewire EVERY match
            pass
        if key in stripped_map:
            new = rewire(ln)
            if new != ln:
                lines[i] = new
                rewired += 1
    with open(PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("rewired %d command lines" % rewired)
    # report any enumerated command that was NOT found (drift guard)
    remaining = [ln for ln in lines if ln.strip() in stripped_map
                 and "git " in ln and "_git " not in ln]
    for ln in remaining:
        print("NOT REWIRED:", ln[:120], file=sys.stderr)


if __name__ == "__main__":
    main()
