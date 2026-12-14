"""离线检查本仓库五个 Skill 的独立分发结构。只读，不加载或执行被测文件。"""

import posixpath
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILLS = Path(__file__).resolve().parents[1] / ".agents" / "skills"
NAMES = (
    "maintain-prd",
    "design-architecture",
    "plan-vertical-slices",
    "design-product-ui",
    "explain-feature-source",
)
MODES = {"modes/standard.md", "modes/persistent.md"}


def require(condition, message):
    """检查失败时保留目录和出错文件信息，优化模式下同样生效。"""
    if not condition:
        raise ValueError(message)


def local_links(page, files):
    """按仓库使用的 Markdown 行内链接解析相对路径，保留大小写并校验本地标题。"""
    for raw in re.findall(r"\]\(([^)\n]+)\)", files[page]):
        url = urlsplit(raw)
        if url.scheme in {"https", "http"}:
            continue
        path = unquote(url.path)
        target = posixpath.normpath(posixpath.join(posixpath.dirname(page), path)) if path else page
        require(not url.netloc and target in files, f"{page} 找不到目录内文件 {raw}")
        if url.fragment:
            headings = re.findall(r"^#+\s+(.+)$", files[target], re.MULTILINE)
            anchors = {title.lower().replace(" ", "-") for title in headings}
            require(unquote(url.fragment) in anchors, f"{page} 找不到目标标题 {raw}")
        yield target


def check_skill(folder):
    """以单个目录为边界，从入口逐层访问说明并检查两份工作流。"""
    require(not folder.is_symlink(), f"目录依赖符号链接 {folder.name}")
    files = {}
    for path in folder.rglob("*"):
        require(not path.is_symlink(), f"分发文件不能依赖符号链接 {path.name}")
        if path.is_file() and path.suffix in {".md", ".yaml"}:
            files[path.relative_to(folder).as_posix()] = path.read_text(encoding="utf-8")

    for name in sorted(MODES | {"SKILL.md", "agents/openai.yaml"}):
        require(files.get(name, "").strip(), f"缺少或留空 {name}")

    entry = files["SKILL.md"]
    header, end, _ = entry.partition("\n---\n")
    require(header.startswith("---\n") and end, "入口缺少 YAML 元数据")
    require(f"name: {folder.name}" in header.splitlines(), "入口名称与目录不符")
    require(MODES <= set(local_links("SKILL.md", files)), "入口缺少模式文件的直接链接")

    # 两份模式文件各自独立，不能只替换标题或互相引用。
    bodies = set()
    for mode in sorted(MODES):
        require(not MODES.intersection(local_links(mode, files)), f"{mode} 引用了模式文件")
        body = files[mode].partition("\n")[2].strip()
        require(body, f"{mode} 缺少正文")
        bodies.add(body)
    require(len(bodies) == len(MODES), "两份模式正文相同")

    seen = set()
    pending = ["SKILL.md"]
    while pending:
        page = pending.pop()
        if page not in seen:
            seen.add(page)
            pending.extend(local_links(page, files))
    unused = sorted(p for p in files if p.endswith(".md") and p not in seen)
    require(not unused, f"入口不可达 {unused}")

    # 每个 Skill 允许独立安装，工作流选择规则应在五个入口保持一致。
    sections = entry.split("\n## ")
    selection = [s for s in sections if all(path in s for path in MODES)]
    require(len(selection) == 1, "普通和持续的入口应在同一节")
    return selection[0].strip()


def main():
    """列出损坏的包和规则分歧，存在问题时以非零退出码结束。"""
    groups = {}
    failed = False
    for name in NAMES:
        try:
            rule = check_skill(SKILLS / name)
        except (OSError, ValueError) as error:
            print(f"{name} — {error}", file=sys.stderr)
            failed = True
        else:
            groups.setdefault(rule, []).append(name)
    if len(groups) > 1:
        print("工作流选择规则不一致，按相同内容分组", *groups.values(), sep="\n", file=sys.stderr)
        failed = True
    if not failed:
        print(f"已检查 {len(NAMES)} 个 Skill 的双模式文件、相对链接和选择规则。")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
