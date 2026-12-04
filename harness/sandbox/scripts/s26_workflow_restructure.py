#!/usr/bin/env python3
"""S2.6 work item B: restructure release.yml's publish job per plan D5.

1. Insert the asset-set guard step (the glob-matched published set vs
   the expected 13 names derived from ${VERSION}; fail on
   missing/unexpected; the lantern-box residue class does NOT fail).
2. Insert the checksum generation step (sorted deterministic sha256sum
   over the 13 expected names; exactly-13-lines assert).
3. Insert the body.md writing step (the VERBATIM current body in a
   quoted heredoc + the fenced ## Checksums section appended at the
   END, after the Downloads table and the attribution footer).
4. Replace the inline `body: |` block with `body_path: body.md`.
   The `files:` globs stay byte-identical; fail_on_unmatched_files and
   generate_release_notes stay.
"""
import sys
from pathlib import Path

REPO = Path("/home/z/my-project/cleanroom")
WF = REPO / ".github" / "workflows" / "release.yml"

EXPECTED_ASSETS = (
    "Proto-Clean-${VERSION}-win7-x64-portable.zip",
    "Proto-Clean-${VERSION}-win7-x86-portable.zip",
    "Proto-Clean-${VERSION}-win-x64-portable.zip",
    "Proto-Clean-${VERSION}-win-x64-setup.exe",
    "Proto-Clean-${VERSION}-macos-10.15-catalina-x86_64-portable.zip",
    "Proto-Clean-${VERSION}-macos-11.0-arm64-portable.zip",
    "proto-clean_${VERSION}-mint21-ubuntu22.04_amd64.deb",
    "proto-clean_${VERSION}-mint22-ubuntu24.04_amd64.deb",
    "proto-clean_${VERSION}-debian12_amd64.deb",
    "Proto-Clean-${VERSION}-linux-x86_64-portable.tar.gz",
    "Proto-Clean-${VERSION}-x86_64.flatpak",
    "Proto-Clean-${VERSION}-android-armeabi-v7a.apk",
    "Proto-Clean-${VERSION}-android-arm64-v8a.apk",
)
assert len(EXPECTED_ASSETS) == 13

text = WF.read_text(encoding="utf-8")
lines = text.split("\n")
# line numbers are 1-based in the file; `lines` is 0-based.
assert lines[547] == "      - name: List assets", lines[547]
assert lines[548] == "        run: ls -la dist/", lines[548]
assert lines[550] == "      - name: Create / update release", lines[550]
assert lines[553] == "          tag_name: v${{ env.VERSION }}", lines[553]
assert lines[554] == "          name: Proto Clean v${{ env.VERSION }}", lines[554]
assert lines[555] == "          body: |", lines[555]
assert lines[703] == "          files: |", lines[703]
assert lines[704:710] == [
    "            dist/*.tar.gz",
    "            dist/*.deb",
    "            dist/*.flatpak",
    "            dist/*.zip",
    "            dist/*-setup.exe",
    "            dist/*.apk",
], lines[704:710]
assert lines[710] == "          fail_on_unmatched_files: true"
assert lines[711] == "          generate_release_notes: true"

# Extract the body content (12-space indent), dedent to column 0.
body_lines = []
for raw in lines[556:703]:  # file lines 557..703
    if raw == "":
        body_lines.append("")
    else:
        assert raw.startswith("            "), repr(raw)
        body_lines.append(raw[12:])
assert not any(l == "BODY_EOF" for l in body_lines)
body_text = "\n".join(body_lines) + "\n"

I10 = " " * 10  # run: block content indent in the YAML file


def heredoc_body():
    out = []
    out.append(f"{I10}cat > body.md <<'BODY_EOF'")
    out.extend((I10 + l) if l else "" for l in body_lines)
    out.append(f"{I10}BODY_EOF")
    return out


guard_step = [
    "      - name: Guard asset set (exactly the 13 expected release assets)",
    "        run: |",
    "          set -euo pipefail",
    "          cd dist",
    '          expected="$(printf \'%s\\n\' \\',
]
guard_step += [f'            "{name}" \\' for name in EXPECTED_ASSETS]
guard_step += [
    '            | sort)"',
    "          # The published set is NOT all of dist/: download-artifact's",
    "          # merge-multiple brings the lantern-box residue into every",
    "          # run, and the six files: globs filter it out. Guard the",
    "          # glob-matched set only — exactly what the release step can",
    "          # upload. Duplicates are undetectable post-merge (dropped per",
    "          # D5); fail_on_unmatched_files already catches empty classes.",
    "          shopt -s nullglob",
 '          published_list="$(mktemp)"',
    "          for f in *.tar.gz *.deb *.flatpak *.zip *-setup.exe *.apk; do",
    '            printf \'%s\\n\' "$f" >> "$published_list"',
    "          done",
    '          published="$(sort "$published_list")"',
    '          rm -f "$published_list"',
    '          if [ "$expected" != "$published" ]; then',
    '            echo "::error::Asset set mismatch - expected exactly the 13 release assets." >&2',
    '            echo "MISSING (expected but not published):" >&2',
    '            comm -23 <(printf \'%s\\n\' "$expected") <(printf \'%s\\n\' "$published") >&2 || true',
    '            echo "UNEXPECTED (published glob-matching files, not expected):" >&2',
    '            comm -13 <(printf \'%s\\n\' "$expected") <(printf \'%s\\n\' "$published") >&2 || true',
    "            exit 1",
    "          fi",
    "          echo \"Asset set OK: exactly the 13 expected release assets present, no unexpected glob-matching files.\"",
    '          printf \'%s\\n\' "$expected" > /tmp/expected-assets.txt',
    "",
]

checksums_step = [
    "      - name: Generate SHA-256 checksums (sorted, deterministic)",
    "        run: |",
    "          set -euo pipefail",
    "          cd dist",
    "          mapfile -t assets < /tmp/expected-assets.txt",
    '          sha256sum "${assets[@]}" > checksums.txt',
    "          # sha256sum itself fails on a missing file; belt-and-braces:",
    '          [ "$(wc -l < checksums.txt)" -eq 13 ] || {',
    '            echo "::error::checksums.txt does not carry exactly 13 lines" >&2',
    "            exit 1",
    "          }",
    "          echo \"--- checksums.txt (13 sorted digests) ---\"",
    "          cat checksums.txt",
    "",
]

body_step = [
    "      - name: Write release body with Checksums section",
    "        run: |",
    "          set -euo pipefail",
]
body_step += heredoc_body()
body_step += [
    "          # The Checksums section goes at the END of body.md (after",
    "          # the Downloads table and the attribution footer); the",
    "          # runbook requires the section in the body, and body.md is",
    "          # not uploaded as an asset (matches none of the files globs).",
    "          printf '\\n## Checksums\\n\\n' >> body.md",
    "          printf '```\\n' >> body.md",
    "          cat dist/checksums.txt >> body.md",
    "          printf '```\\n' >> body.md",
    "          echo \"--- body.md tail (the Checksums section) ---\"",
    "          tail -n 17 body.md",
    "",
]

new_lines = (
    lines[:549]            # through `run: ls -la dist/` (file line 549)
    + [""]                  # blank line 550
    + guard_step
    + checksums_step
    + body_step
    + [
        "      - name: Create / update release",
        "        uses: softprops/action-gh-release@v2",
        "        with:",
        "          tag_name: v${{ env.VERSION }}",
        "          name: Proto Clean v${{ env.VERSION }}",
        "          body_path: body.md",
    ]
    + lines[703:]           # from `files: |` (file line 704) to the end
)
new_text = "\n".join(new_lines)

# --- self-verification -------------------------------------------------
import yaml

old_yaml = yaml.safe_load(text)
new_yaml = yaml.safe_load(new_text)

old_pub = old_yaml["jobs"]["publish"]
new_pub = new_yaml["jobs"]["publish"]


def steps_of(job):
    return [s.get("name", s.get("uses", "?")) for s in job["steps"]]


print("OLD publish steps:", steps_of(old_pub))
print("NEW publish steps:", steps_of(new_pub))

old_release = [s for s in old_pub["steps"]
               if s.get("uses", "").startswith("softprops")][0]
new_release = [s for s in new_pub["steps"]
               if s.get("uses", "").startswith("softprops")][0]

# 1. body verbatim: the old inline body == the heredoc content
heredoc_start = new_lines.index(I10 + "cat > body.md <<'BODY_EOF'")
heredoc_end = new_lines.index(I10 + "BODY_EOF")
heredoc_content = "\n".join(
    (l[10:] if l else "") for l in new_lines[heredoc_start + 1:heredoc_end]
) + "\n"
assert heredoc_content == body_text == old_release["with"]["body"], (
    "body text not byte-identical")
print("PASS: body verbatim (old inline body == heredoc content)")

# 2. files globs byte-identical
assert new_release["with"]["files"] == old_release["with"]["files"]
print("PASS: files globs byte-identical:", new_release["with"]["files"])

# 3. body_path wired, no inline body
assert new_release["with"]["body_path"] == "body.md"
assert "body" not in new_release["with"]
print("PASS: body_path wired, inline body gone")

# 4. unchanged keys
for key in ("tag_name", "name", "fail_on_unmatched_files",
            "generate_release_notes"):
    assert new_release["with"][key] == old_release["with"][key], key
print("PASS: tag_name/name/fail_on_unmatched_files/generate_release_notes unchanged")

# 5. the job's other bits unchanged (needs, runs-on, permissions...)
for key in ("needs", "runs-on"):
    assert new_pub[key] == old_pub[key], key
assert list(new_yaml["jobs"].keys()) == list(old_yaml["jobs"].keys())
assert new_yaml["env"] == old_yaml["env"]
assert new_yaml.get("permissions") == old_yaml.get("permissions")
assert list(k for k in new_yaml if k != "jobs") == list(
    k for k in old_yaml if k != "jobs")
print("PASS: job-level structure + env + top-level keys unchanged")

# 6. step order: checkout -> download -> List -> Guard -> Checksums -> Body -> release
names = steps_of(new_pub)
assert names == [
    "actions/checkout@v4", "actions/download-artifact@v4",
    "List assets",
    "Guard asset set (exactly the 13 expected release assets)",
    "Generate SHA-256 checksums (sorted, deterministic)",
    "Write release body with Checksums section",
    "Create / update release",
], names
print("PASS: step order verified")

WF.write_text(new_text, encoding="utf-8")
print("WROTE:", WF, "lines:", new_text.count("\n"))
