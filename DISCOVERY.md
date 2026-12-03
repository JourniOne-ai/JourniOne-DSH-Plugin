# JourniOne · DSH 发现页

[English](#english)

JourniOne 使用 DSH 原生的「插件 → 发现」页发布插件卡片和详情。该页面由宿主提供，本仓库提供可订阅的 format-1 索引，以及随插件交付的中英文图文详情；无需另装网页插件。

## 添加索引源

在 DSH 的「插件 → 实验性插件」中开启「自定义插件索引」，进入「发现 → 添加索引源」，粘贴以下地址：

```text
https://raw.githubusercontent.com/JourniOne-ai/JourniOne-DSH-Plugin/main/index.json
```

搜索 `JourniOne` 或「旅行」，打开卡片，即可查看路书、地图、酒店与航班介绍、版本和来源。点击安装后，由 DSH 显示确认框；核对 JourniOne 仓库和完整提交，再确认安装。

索引由 JourniOne 自行维护，未加入 DSH 内置或官方目录。DSH 没有默认索引源；GitHub 的 `dsh-plugin` 标签不能代替添加索引源。订阅地址在需要时更新，安装地址固定到已发布插件的完整 Git 提交。图标内联在索引中，详情图片由宿主从同一固定提交读取。

## 版本与展示

- 推荐验收环境：DSH `0.2.2-rc.5`。索引所列插件为已验证的 `journione-dsh-plugin@0.1.4`，兼容范围与该包一致。
- 发现页卡片：中英文标题和描述、JourniOne 图标、发布者、旅行分类、MCP/旅行路书标签、版本与发布日期。
- 详情页：由 `locale/en.json`、`locale/zh.json` 的 `meta.detail` 指向包内 `docs/DETAIL.en.md`、`docs/DETAIL.zh.md`；复用已有产品介绍与五张截图。
- GitHub Raw 无法访问时，先排查网络；也可将原样的 `index.json` 放到可访问的静态主机，以直接返回 2xx、无重定向的 URL 添加。此方法仅替换索引的访问地址，插件安装和详情资源仍来自 GitHub。
- 没有「发现」标签时，先确认自定义插件索引已开启。其余平台版本没有在本次发现流程中逐一实测。

## 维护和预览

在本仓库运行（Python 3.9+、Git）：

```sh
python3 scripts/build-discovery.py
python3 scripts/build-discovery.py --check --preview .tmp/discovery-preview.html
```

生成器读取最后一次修改 `package.json` 的提交；可以用 `--commit <完整 SHA>` 显式指定已发布提交。名称、版本、兼容范围、本地化元数据、图标和发布时间均读取该提交，不执行插件代码，也不填写尚未发布的版本。预览是中英双语内容预览，实际布局以 DSH 宿主为准。

GitHub Actions 的 **DSH discovery check** 工作流使用官方 rc.5 校验器和实际宿主验证索引搜索、中英文详情及图片，并保存页面验收证据。测试不会自动安装索引中的插件，也不会生成路书或创建付费预订。

## English

Enable **Plugins → Experimental plugins → Custom plugin indexes**, then open **Discover → Add index source** and paste the Raw URL above. Search for JourniOne, open its entry, and review the pinned repository and full commit in DSH's installation confirmation.

This is a publisher-maintained index, not an official DSH listing. It lists the released plugin 0.1.4 and reuses its bilingual `meta.detail` documents and bundled images. Recommended discovery test host: DSH 0.2.2-rc.5. The index icon is inline; Git installation and detail files still require GitHub access. The generated HTML previews the same card and detail content, while DSH owns the actual interface.

## 官方依据 / References

- [打包与安装插件](https://deepseek-harness.github.io/deepseek-harness/develop/basic/publish)
- [插件索引：启用发现、发布与格式](https://deepseek-harness.github.io/deepseek-harness/guide/plugin-market)
- [rc.5 索引校验器](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.5/packages/util/plugin-market-index/README.md)
- [rc.5 发现界面](https://github.com/deepseek-ai/deepseek-harness/blob/dsh-v0.2.2-rc.5/packages/client/ui-plugin-market/README.md)
