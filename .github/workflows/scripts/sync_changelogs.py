import json
import os
import re
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
PROJECT = REPO.split("/", 1)[-1]


def clean_section(text: str) -> str:
    text = text.replace("\r\n", "\n")
    text = re.sub(
        r"^\s*(?:#{1,4}\s*)?\*{0,2}(?:Full Changelog|Journal complet des modifications)\s*:?\*{0,2}.*$",
        "",
        text,
        flags=re.MULTILINE | re.IGNORECASE,
    )
    text = re.sub(r"(?:\n\s*---\s*)+$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def split_bilingual_body(body: str):
    if not body:
        return "", ""
    body = body.replace("\r\n", "\n")
    body = re.sub(r"^.*🇫🇷.*\|.*🇬🇧.*$", "", body, flags=re.MULTILINE).strip()

    fr_match = re.search(
        r"^#{2,3}\s*(?:🇫🇷\s*)?(?:Français|French)\b[^\n]*\n(.*?)(?=^#{2,3}\s*(?:🇬🇧\s*)?(?:English|Anglais)\b|\Z)",
        body,
        flags=re.DOTALL | re.MULTILINE | re.IGNORECASE,
    )
    en_match = re.search(
        r"^#{2,3}\s*(?:🇬🇧\s*)?(?:English|Anglais)\b[^\n]*\n(.*?)(?=^#{2,3}\s*(?:🇫🇷\s*)?(?:Français|French)\b|\Z)",
        body,
        flags=re.DOTALL | re.MULTILINE | re.IGNORECASE,
    )
    if en_match and fr_match:
        return clean_section(en_match.group(1)), clean_section(fr_match.group(1))

    cleaned = clean_section(body)
    return cleaned, cleaned


def default_header(lang: str) -> str:
    if lang == "en":
        return (
            "# Changelog\n\n"
            "🇬🇧 **English** | 🇫🇷 **[Français](CHANGELOG.fr.md)**\n\n"
            f"All notable changes to **{PROJECT}** are documented in this file.\n\n"
            "---\n\n"
        )
    return (
        "# Journal des modifications (Changelog)\n\n"
        "🇬🇧 **[English](CHANGELOG.md)** | 🇫🇷 **Français**\n\n"
        f"Toutes les modifications notables apportées à **{PROJECT}** sont documentées dans ce fichier.\n\n"
        "---\n\n"
    )


def upsert_release(path: Path, lang: str, tag: str, date_str: str, content: str):
    existing = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else default_header(lang)

    # Isole les définitions de liens Markdown en bas ([tag]: https://...)
    link_re = re.compile(r"(?m)^\[([^\]]+)\]:\s+(\S+)\s*$")
    links = {}
    body_only = existing
    first_link = link_re.search(existing)
    if first_link:
        tail = existing[first_link.start():]
        if all(not ln.strip() or link_re.match(ln) for ln in tail.splitlines()):
            body_only = existing[:first_link.start()].rstrip() + "\n"
            for m in link_re.finditer(tail):
                links[m.group(1)] = m.group(2)

    m = re.search(r"(?m)^## ", body_only)
    if m:
        header = body_only[:m.start()].rstrip() + "\n\n"
        rest = body_only[m.start():]
    else:
        header = body_only.rstrip() + "\n\n"
        rest = ""

    entry = f"## [{tag}] - {date_str}\n\n"
    if content:
        entry += f"{content}\n\n"
    entry += "---\n"

    sec_re = re.compile(
        rf"(?ms)^## (?:\[{re.escape(tag)}\]|{re.escape(tag)}\b).*?(?=^## |\Z)"
    )
    if sec_re.search(rest):
        new_rest = sec_re.sub(entry + "\n", rest, count=1)
    else:
        new_rest = entry + ("\n" + rest.lstrip("\n") if rest.strip() else "")

    # Trouve le tag précédent pour le lien compare
    tags = re.findall(r"(?m)^## \[?([^\]\s]+)\]?", new_rest)
    repo_url = f"https://github.com{REPO}"
    if tags:
        links["Unreleased"] = f"{repo_url}/compare/{tags[0]}...HEAD"
    if tag in tags:
        idx = tags.index(tag)
        if idx + 1 < len(tags):
            links[tag] = f"{repo_url}/compare/{tags[idx + 1]}...{tag}"
        else:
            links[tag] = f"{repo_url}/releases/tag/{tag}"

    out = (header + new_rest).rstrip() + "\n"
    if links:
        out += "\n" + "\n".join(f"[{k}]: {v}" for k, v in links.items()) + "\n"
    path.write_text(out, encoding="utf-8")


def main():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    rel = event.get("release")
    if not rel or rel.get("draft") or rel.get("prerelease"):
        return

    tag = rel["tag_name"].strip()
    pub_date = rel.get("published_at") or rel.get("created_at") or ""
    date_str = pub_date[:10] if pub_date else ""
    en_text, fr_text = split_bilingual_body(rel.get("body") or "")

    upsert_release(Path("CHANGELOG.md"), "en", tag, date_str, en_text)
    upsert_release(Path("CHANGELOG.fr.md"), "fr", tag, date_str, fr_text)


if __name__ == "__main__":
    main()
