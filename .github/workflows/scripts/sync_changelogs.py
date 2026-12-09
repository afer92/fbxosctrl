import json
import os
import re
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
PROJECT = REPO.split("/", 1)[-1]


def clean_section(text: str) -> str:
    text = text.replace("\r\n", "\n")
    text = re.sub(
        r"^\s*(?:#{1,4}\s*)?\*{0,2}"
        r"(?:Full Changelog|Journal complet des modifications)"
        r"\s*:?\*{0,2}.*$",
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
        r"^#{2,3}\s*(?:🇫🇷\s*)?(?:Français|French)\b[^\n]*\n"
        r"(.*?)(?=^#{2,3}\s*(?:🇬🇧\s*)?(?:English|Anglais)\b|\Z)",
        body,
        flags=re.DOTALL | re.MULTILINE | re.IGNORECASE,
    )
    en_match = re.search(
        r"^#{2,3}\s*(?:🇬🇧\s*)?(?:English|Anglais)\b[^\n]*\n"
        r"(.*?)(?=^#{2,3}\s*(?:🇫🇷\s*)?(?:Français|French)\b|\Z)",
        body,
        flags=re.DOTALL | re.MULTILINE | re.IGNORECASE,
    )
    if en_match and fr_match:
        return clean_section(en_match.group(1)), clean_section(fr_match.group(1))

    cleaned = clean_section(body)
    return cleaned, cleaned


def extract_subtitle(rel_name: str, raw_tag: str, ver: str) -> str:
    name = (rel_name or "").strip()
    if not name or name in (raw_tag, ver, f"v{ver}"):
        return ""
    return re.sub(
        rf"^(?:v?{re.escape(ver)})\s*(?:[-—–:|]\s*)?",
        "",
        name,
        flags=re.IGNORECASE,
    ).strip()


def default_header(lang: str) -> str:
    if lang == "en":
        return (
            "# Changelog\n\n"
            "🇬🇧 **English** | 🇫🇷 **[Français](CHANGELOG.fr.md)**\n\n"
            f"All notable changes to **{PROJECT}** are documented in this file.\n\n"
            "## [Unreleased]\n\n"
            "---\n\n"
        )
    return (
        "# Journal des modifications (Changelog)\n\n"
        "🇬🇧 **[English](CHANGELOG.md)** | 🇫🇷 **Français**\n\n"
        f"Toutes les modifications notables apportées à **{PROJECT}** "
        "sont documentées dans ce fichier.\n\n"
        "## [Unreleased]\n\n"
        "---\n\n"
    )


def upsert_release(
    path: Path,
    lang: str,
    raw_tag: str,
    ver: str,
    date_str: str,
    subtitle: str,
    content: str,
):
    if path.exists():
        existing = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    else:
        existing = default_header(lang)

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

    unrel = re.search(r"(?ms)^## \[Unreleased\].*?(?=^## |\Z)", body_only)
    if unrel:
        header = body_only[:unrel.end()].rstrip() + "\n\n"
        rest = body_only[unrel.end():]
    else:
        first_sec = re.search(r"(?m)^## ", body_only)
        if first_sec:
            header = body_only[:first_sec.start()].rstrip() + "\n\n"
            rest = body_only[first_sec.start():]
        else:
            header = body_only.rstrip() + "\n\n"
            rest = ""

    entry_lines = [f"## [{ver}] - {date_str}", ""]
    if subtitle and not content.lstrip().startswith("### "):
        entry_lines.extend([f"### {subtitle}", ""])
    if content:
        entry_lines.extend([content, ""])
    entry_lines.append("---")
    entry = "\n".join(entry_lines)

    sec_re = re.compile(
        rf"(?ms)^## (?:\[v?{re.escape(ver)}\]|v?{re.escape(ver)}\b)"
        r".*?(?=^## |\Z)"
    )
    if sec_re.search(rest):
        new_rest = sec_re.sub(entry + "\n\n", rest, count=1)
    else:
        new_rest = entry + ("\n\n" + rest.lstrip("\n") if rest.strip() else "")

    if links:
        versions = re.findall(r"(?m)^## \[([^\]]+)\]", new_rest)
        repo_url = f"https://github.com/{REPO}"
        if "Unreleased" in links and versions:
            links["Unreleased"] = f"{repo_url}/compare/{raw_tag}...HEAD"
        if ver in versions:
            idx = versions.index(ver)
            if idx + 1 < len(versions):
                prev_ver = versions[idx + 1]
                links[ver] = f"{repo_url}/compare/{prev_ver}...{raw_tag}"
            else:
                links[ver] = f"{repo_url}/releases/tag/{raw_tag}"

        ordered_keys = []
        if "Unreleased" in links:
            ordered_keys.append("Unreleased")
        for v in versions:
            if v in links and v not in ordered_keys:
                ordered_keys.append(v)
        for k in links:
            if k not in ordered_keys:
                ordered_keys.append(k)
        links = {k: links[k] for k in ordered_keys}

    out = (header + new_rest).rstrip() + "\n"
    if links:
        out += "\n" + "\n".join(f"[{k}]: {v}" for k, v in links.items()) + "\n"
    path.write_text(out, encoding="utf-8")


def main():
    event_path = Path(os.environ["GITHUB_EVENT_PATH"])
    event = json.loads(event_path.read_text(encoding="utf-8"))
    rel = event.get("release")
    if not rel or rel.get("draft") or rel.get("prerelease"):
        return

    raw_tag = rel["tag_name"].strip()
    ver = raw_tag.lstrip("v")
    pub_date = rel.get("published_at") or rel.get("created_at") or ""
    date_str = pub_date[:10] if pub_date else ""
    subtitle = extract_subtitle(rel.get("name") or "", raw_tag, ver)
    en_text, fr_text = split_bilingual_body(rel.get("body") or "")

    upsert_release(
        Path("CHANGELOG.md"), "en", raw_tag, ver, date_str, subtitle, en_text
    )
    upsert_release(
        Path("CHANGELOG.fr.md"), "fr", raw_tag, ver, date_str, subtitle, fr_text
    )


if __name__ == "__main__":
    main()
