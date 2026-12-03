"""Generate a DSH format-1 index from the committed plugin, without network access."""
import argparse
import base64
import html
import json
import mimetypes
import re
import subprocess
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/JourniOne-ai/JourniOne-DSH-Plugin"
INDEX_URL = "https://raw.githubusercontent.com/JourniOne-ai/JourniOne-DSH-Plugin/main/index.json"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def read(commit, path):
    return git("show", f"{commit}:{path}")


def data_url(data, kind):
    return f"data:{kind};base64," + base64.b64encode(data).decode("ascii")


def build(commit):
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Expected a full 40-character Git commit")
    manifest = json.loads(read(commit, "package.json"))
    assert manifest.get("private") is not True and manifest["dsh"]["bundle"]["patch"]
    icon = read(commit, manifest["icon"].removeprefix("./"))
    assert len(icon) <= 32768
    locales = {lang: json.loads(read(commit, f"locale/{lang}.json"))["meta"] for lang in ("en", "zh")}
    for value in locales.values():
        path = PurePosixPath(value["detail"])
        assert not path.is_absolute() and ".." not in path.parts and len(path.parts) > 1
        read(commit, str(path))
    plugin = {
        "name": manifest["name"],
        "title": {lang: meta["title"] for lang, meta in locales.items()},
        "description": {lang: meta["description"] for lang, meta in locales.items()},
        "icon": data_url(icon, "image/svg+xml"),
        "author": manifest["author"],
        "homepage": manifest["homepage"],
        "repository": {"url": REPOSITORY},
        "metadata": {"category": "travel", "labels": ["mcp", "journal"],
                     "keywords": manifest["keywords"] + ["旅行", "路书", "酒店", "航班", "map", "itinerary"]},
        "versions": [{"version": manifest["version"],
                      "publishTimestamp": int(git("show", "-s", "--format=%ct", commit)),
                      "source": {"type": "git", "url": REPOSITORY, "commit": commit},
                      "engines": {"dsh": manifest["engines"]["dsh"]}}],
    }
    return {"format": 1, "title": {"en": "JourniOne plugins", "zh": "JourniOne 旅行插件"},
            "description": {"en": "JourniOne's publisher-maintained travel plugin index for DSH.",
                            "zh": "JourniOne 自行维护的 DSH 旅行插件索引。"},
            "metadata": {"categories": {"travel": {"title": {"en": "Travel", "zh": "旅行"}}},
                         "labels": {"mcp": {"title": {"en": "MCP", "zh": "MCP"}},
                                    "journal": {"title": {"en": "Travel Journal", "zh": "旅行路书"}}}},
            "plugins": [plugin]}


def inline(text):
    value = html.escape(text)
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    value = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", value)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener noreferrer">\1</a>', value)


def preview(index, commit):
    """A standalone content preview; DSH itself renders the actual Discover UI."""
    plugin = index["plugins"][0]
    views = []
    for lang in ("zh", "en"):
        meta = json.loads(read(commit, f"locale/{lang}.json"))["meta"]
        path = PurePosixPath(meta["detail"])
        blocks = []
        for paragraph in read(commit, str(path)).decode().split("\n\n"):
            paragraph = paragraph.strip()
            image = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", paragraph)
            if image:
                target = path.parent / image[2]
                assert ".." not in target.parts and not target.is_absolute()
                url = data_url(read(commit, str(target)), mimetypes.guess_type(str(target))[0] or "application/octet-stream")
                blocks.append(f'<img alt="{html.escape(image[1], quote=True)}" src="{url}">')
            elif paragraph.startswith("#"):
                heading = re.match(r"(#{1,6}) (.*)", paragraph)
                assert heading, "Preview supports ATX headings"
                level = min(len(heading[1]) + 1, 6)
                blocks.append(f"<h{level}>{inline(heading[2])}</h{level}>")
            elif paragraph:
                assert "<" not in paragraph, "Raw HTML is not supported in DSH detail documents"
                blocks.append(f"<p>{inline(paragraph)}</p>")
        views.append(f'''<section data-language="{lang}" {'hidden' if lang == 'en' else ''}>
<div class="card"><img class="icon" src="{plugin['icon']}" alt="JourniOne"><div><h2>{html.escape(plugin['title'][lang])}</h2><p>{html.escape(plugin['description'][lang])}</p><small>JourniOne · {plugin['versions'][0]['version']} · MCP · Travel Journal</small></div></div>
<article>{''.join(blocks)}</article></section>''')
    return '''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>JourniOne · DSH Discover preview</title><style>
*{box-sizing:border-box}body{margin:0;background:#f6f5f2;color:#242321;font:16px/1.75 system-ui,sans-serif}main{max-width:920px;margin:auto;padding:32px 22px}header{display:flex;align-items:center;justify-content:space-between;gap:16px}h1{font-size:26px}h2{font-size:23px;margin:0 0 12px}h3{font-size:21px;margin:32px 0 12px}p{margin:12px 0}button,.link{border:1px solid #c9c4ba;border-radius:24px;background:white;color:inherit;padding:9px 18px;cursor:pointer;text-decoration:none}button:focus-visible,a:focus-visible{outline:3px solid #876247;outline-offset:3px}button[aria-pressed=true]{background:#392c21;color:white}.note,small{color:#6b665f;font-size:13px}.card,article,.source{background:white;border:1px solid #e5e1da;border-radius:20px;padding:26px;margin-top:20px}.card{display:flex;gap:20px;align-items:center}.card p{margin:0 0 10px}.icon{width:64px;height:64px;flex:none}article img{width:100%;height:auto;display:block;border-radius:12px;margin:24px 0}article h2{font-size:27px}a{color:#765136}.source{overflow-wrap:anywhere}.source code{font-size:12px}[hidden]{display:none!important}@media(max-width:600px){main{padding:18px 14px}header{align-items:flex-start;flex-direction:column}.card,article,.source{padding:18px}.card{align-items:flex-start;gap:12px}.icon{width:42px;height:42px}h2{font-size:20px}}
</style><main><header><h1>JourniOne · 发现页内容预览</h1><div><button data-lang="zh" aria-pressed="true">中文</button> <button data-lang="en" aria-pressed="false">English</button></div></header>
<p class="note">本页预览索引卡片与包内详情内容；实际发现界面由 DSH 提供。</p>''' + ''.join(views) + f'''
<aside class="source"><strong>添加索引源 / Add index source</strong><p><code>{INDEX_URL}</code></p><p>DSH → 插件 / Plugins → 实验性插件 / Experimental → 自定义插件索引 / Custom plugin indexes → 发现 / Discover → 添加索引源 / Add index source</p><p><a href="{REPOSITORY}/tree/{commit}" target="_blank" rel="noopener noreferrer">查看固定的安装来源 / View pinned source</a></p><small>Commit: {commit}</small></aside></main>
<script>document.querySelectorAll('[data-lang]').forEach(button=>button.addEventListener('click',()=>{{document.documentElement.lang=button.dataset.lang;document.querySelectorAll('[data-language]').forEach(view=>view.hidden=view.dataset.language!==button.dataset.lang);document.querySelectorAll('[data-lang]').forEach(other=>other.setAttribute('aria-pressed',String(other===button)));}}));</script></html>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", help="Commit containing the released plugin; defaults to the last package.json change")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--preview", type=Path, help="Write a standalone bilingual HTML content preview")
    args = parser.parse_args()
    commit = args.commit or git("log", "-1", "--format=%H", "--", "package.json").decode().strip()
    index = build(commit)
    data = json.dumps(index, ensure_ascii=False, indent=2) + "\n"
    output = ROOT / "index.json"
    if args.check:
        if output.read_text() != data:
            raise SystemExit("index.json differs from the pinned plugin metadata; regenerate it")
    else:
        output.write_text(data)
    if args.preview:
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        args.preview.write_text(preview(index, commit))
    print(f"{'Checked' if args.check else 'Generated'} {index['plugins'][0]['name']}@{index['plugins'][0]['versions'][0]['version']} at {commit}")


if __name__ == "__main__":
    main()
