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
        if value.startswith("https://github.com/IndustriAgents/.github/blob/main/"):
            if not Path(value.split("/blob/main/")[1].split("#")[0]).is_file():
                errors.append(value)
        elif url.scheme == "https" and url.hostname in {
            "github.com", "industriagents.com", "arxiv.org"
        }:
            links.add(value.split("#")[0])
        elif not url.scheme and not (page.parent / url.path).exists():
            errors.append(str(page) + " -> " + value)

for link in sorted(links):
    result = subprocess.run(["curl", "--max-time", "15", "--retry", "1",
                             "--proto", "=https", "-sSL", "-w", "%{http_code}", "-o", "/dev/null", link],
                            capture_output=True, text=True)
    if result.stdout == "403" and urlsplit(link).hostname == "industriagents.com":
        print(f"::warning::Runner access denied. Verify from a local network: {link}")
    elif result.returncode or not result.stdout.startswith("2"):
        errors.append(link)
if errors:
    raise SystemExit("\n".join(errors))
print(f"Checked {len(links)} URLs and local guide links")
