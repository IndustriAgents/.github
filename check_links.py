"""Check community guides and published project entry points."""
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit

links = set()
errors = []
for page in [*Path(".").glob("*.md"), Path("profile/README.md")]:
    for value in re.findall(r"\]\(([^)]+)\)", page.read_text()):
        url = urlsplit(value)
        if url.scheme == "https" and url.hostname in {
            "github.com", "industriagents.com", "arxiv.org"
        }:
            links.add(value.split("#")[0])
        elif not url.scheme and not (page.parent / url.path).exists():
            errors.append(str(page) + " -> " + value)

for link in sorted(links):
    result = subprocess.run(["curl", "--max-time", "15", "--retry", "1",
                             "--proto", "=https", "-fsSL", "-o", "/dev/null", link])
    if result.returncode:
        errors.append(link)
if errors:
    raise SystemExit("\n".join(errors))
print(f"Verified {len(links)} URLs and local guide links")
