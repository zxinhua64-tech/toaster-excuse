from pathlib import Path

JOKE = 'I didn\'t burn it; I gave your sourdough a deep tan because it kept bragging about being "golden" - now it\'s auditioning as charcoal.'

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(JOKE + "\n", encoding="utf-8")
