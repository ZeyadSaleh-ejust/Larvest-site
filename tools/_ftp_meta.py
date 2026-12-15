import os
import re
import urllib.request
import xml.etree.ElementTree as ET

xml_path = os.path.join(os.environ["APPDATA"], "FileZilla", "filezilla.xml")
if os.path.exists(xml_path):
    text = open(xml_path, encoding="utf-8", errors="replace").read()
    for label in ("Last server", "Remote path", "Site", "Host"):
        pass
    paths = sorted(set(re.findall(r"/home/[^\"<\s]+|/public_html[^\"<\s]*", text)))
    print("filezilla paths:", paths[:40])

local = r"F:\zizo\new_larvest\Larvest-site\Frontend\out\en\crop-health\index.html"
local_html = open(local, encoding="utf-8", errors="replace").read()
local_scripts = re.findall(r"/_next/static/[^\"']+", local_html)
print("local scripts", len(local_scripts))
print("local sample", local_scripts[:5])

req = urllib.request.Request(
    "https://larvest.ai/en/crop-health/",
    headers={"User-Agent": "LarvestDeployCheck"},
)
with urllib.request.urlopen(req, timeout=30) as resp:
    live = resp.read().decode("utf-8", "replace")
    print("live status", resp.status, "len", len(live))
live_scripts = re.findall(r"/_next/static/[^\"']+", live)
print("live scripts", len(live_scripts))
print("live sample", live_scripts[:5])
print("same scripts", set(local_scripts) == set(live_scripts))
only_local = sorted(set(local_scripts) - set(live_scripts))[:8]
only_live = sorted(set(live_scripts) - set(local_scripts))[:8]
print("only local", only_local)
print("only live", only_live)
