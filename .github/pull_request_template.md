<!-- 感谢贡献。中英文任选一种填写，不适用的项可以删掉。流程说明见仓库根目录的 CONTRIBUTING.md。 -->
<!-- Thanks for contributing. Fill this in in Chinese or English and delete what does not apply. The process is described in CONTRIBUTING.md at the repository root. -->

## 改了什么 / What changed

<!-- 涉及的页面或工具，一两句话说明改动 / The pages or tools involved, and the change in a sentence or two -->

## 为什么 / Why

<!-- 要解决的问题；有关联的 Issue 或提案就写 #编号 / The problem this solves; reference related issues or proposals as #123 -->

## 本地检查 / Local checks

提交前在本地运行；CI 运行的是同样五项。
Run these before you submit. CI runs the same five checks.

```bash
python tools/kb_index/build_index.py --check
python tools/kb_index/build_field_dictionary.py --check
python tools/kb_index/check_links.py
python tools/kb_index/draft_notice.py --check
python -m unittest discover -s tools/kb_index/tests
```

新增或修改了索引覆盖的页面，先运行 `python tools/kb_index/build_index.py` 重建；修改了字段字典源数据，先运行 `python tools/kb_index/build_field_dictionary.py` 重建。
After adding or changing a page the index covers, rebuild it first with `python tools/kb_index/build_index.py`; after changing the field dictionary source data, rebuild it first with `python tools/kb_index/build_field_dictionary.py`.

## 检查清单 / Checklist

- [ ] 已读 `AGENTS.md`：页面放在对应目录，文件名符合命名约定。 / I have read `AGENTS.md`: pages are in the right directory and file names follow the naming rules.
- [ ] 链接用相对路径并带 `.md` 扩展名；锚点指向真实标题；改过标题的已全库检索旧锚点。 / Links are relative and end in `.md`; anchors point to real headings; old anchors were searched for after a heading was renamed.
- [ ] 新页面已从 `wiki/home.md` 或所属总览页链接进去。 / A new page is linked from `wiki/home.md` or its overview page.
- [ ] 图片放在 `wiki/images/` 下，用相对路径，alt 文本描述内容，没有直链上游图床。 / Images are under `wiki/images/`, use relative paths, have descriptive alt text and are not hot-linked from the upstream repository.
- [ ] `wiki/settings/` 下的页面正文全英文，不含源文件名、类名、原始类型名或仓库路径。 / Pages under `wiki/settings/` are English only and contain no source file names, class names, raw type names or repository paths.
- [ ] 没有链接到上游仓库的原始路径；没有提交内部工作记录、样本清单、凭据或个人信息。 / No links to upstream repository paths; no internal working records, sample lists, credentials or personal information.
- [ ] 页面顶部的草案状态提示由 `python tools/kb_index/draft_notice.py` 生成，没有手写、手改或手删。 / Draft notices at the top of pages were placed by `python tools/kb_index/draft_notice.py`, not written, edited or removed by hand.
- [ ] 上面的本地检查全部通过。 / All local checks above pass.
- [ ] 规范变更（字段、类型、版本规则、兼容性、「应 / 不应」表述）：已先提提案 Issue 并通过评审，本 PR 链接该提案，受影响的页面已一起修改。 / Change to the specification (fields, types, version rules, compatibility, 应 / 不应 "shall / shall not" statements): a proposal issue was reviewed first, this PR links to it, and the affected pages were changed together.

## 关联 Issue / 提案 / Related issues and proposals
