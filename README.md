# Ahmed Alaqab — static academic website source

Original HTML/CSS website by Ahmed Alaqab. This is a separate static website implementation,
not a copy of the GitHub profile repository. It links to that profile and existing software.
The owner confirmed code ownership and MIT public-release authorization.

## Functionality and requirements

One responsive HTML page with inline CSS, research interests, owner-supplied publication
references, professional links, section navigation, keyboard focus styles and a small original
SVG favicon. No JavaScript, trackers, external stylesheets, hosted-data backend, credentials
or dependency installation is required. Python is optional for local serving/tests.

Open index.html directly in a browser, or from the repository root run:

```text
python -m http.server 8000 --bind 127.0.0.1
```

Then open http://127.0.0.1:8000. This serves only the local static files until stopped.
[Visit the academic website](https://ahmedalaqab33-source.github.io/ahmed-alaqab-academic-website/). The GitHub Pages workflow tests the page and publishes only index.html and favicon.svg after a successful main-branch check.

## Content and verification scope

The page links the aggregate pharmacovigilance verification, review quality tools and selected publications. Source provenance describes the earlier snapshot. Check the release manifest for the current files.
Biography/publication metadata are owner-supplied; this code release does not independently
certify credentials, authorship, journal acceptance or DOI availability. External DOI retrieval
was unavailable during this review, so external-link availability is not claimed as tested.
No article full text, abstract, figure, clinical data or third-party branding asset is bundled.

Run `python -B -m unittest discover -s tests -v` for static structure checks. See
docs/VERIFICATION.md for observed results. These checks are not a complete accessibility
or cross-browser audit. Manual review before any later deployment remains appropriate.

## Attribution, data and maintenance

MIT license, copyright Ahmed Alaqab; external destinations retain their own terms. The Pages workflow is included. SOURCE_PROVENANCE.json records source hashes.
No scientific validation is claimed for this communication artifact. Cite the repository and
commit if reusing its code; no research DOI is assigned. Use GitHub Issues for maintenance.

## Check the site before hosting

Run the static tests before starting the loopback server. Then use Tab to reach the skip link and follow Projects, Publications and Contact at a narrow viewport. A section link should move focus or scroll to its target without a network request. External profile links require a separate online check. Passing the local checks says nothing about the availability of a deployed site.

### Verify the downloaded files

In a fresh checkout, run this optional Python 3.9+ check from the repository root using the standard library. It compares listed files byte for byte, including line endings. It cannot authenticate the manifest itself or detect extra files. Compare the commit with the intended revision independently.

~~~python
from pathlib import Path
import hashlib, json

files = json.loads(Path("RELEASE_MANIFEST.json").read_text(encoding="utf-8"))["files"]
for item in files:
    path = Path(item["path"])
    if path.is_absolute() or ".." in path.parts or not path.is_file():
        raise SystemExit(f"Check path: {path}")
    data = path.read_bytes()
    if len(data) != item["bytes"] or hashlib.sha256(data).hexdigest() != item["sha256"]:
        raise SystemExit(f"Content differs: {path}")
print(f"Matched {len(files)} listed files")
~~~
