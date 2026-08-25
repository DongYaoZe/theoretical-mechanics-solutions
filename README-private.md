# 内部维护说明

## 权威仓库

双册力学习题解答继续维护在 `theoretical-mechanics-solutions`。临时的 `mechanics-solutions` 及 `work-mu-U00`--`work-mu-U07` 只保留为本轮上册并行整理的中间来源，不作为后续成书仓库。

## 当前结构

- 总主文件：`力学习题解答.tex`；
- 上册入口：`01上册答案.tex`，239 题；
- 下册入口：`02下册答案.tex`，212 题；
- 合计：451 题；
- 上册题面：`upper/solutions/`；
- 上册裁图：`upper/figures/`；
- 下册原有 `solutions/`、`figures/` 保持不动。

上册原书书后分组 0--16 与教材章号不同。正文显示原书题号，内部标签统一为 `ex:u:<题号>`；下册保留 `ex:<章>.<题>`。不要取消这一命名空间，否则双册中 1.x--13.x 标签会冲突。

## 配图

习题关键图以原书局部裁图为准，不重新补画近似 TikZ。上册当前 103 张，下册当前 23 张。不要在成书正文中加入“原书扫描件”“不再使用 TikZ”等编辑说明。

## 编译与验收

正式编译只使用 TeXPage，不做本地 TeX 编译。发布前至少检查：

1. 上册 239 个 `exercise` / 239 个非空 `solution`，下册 212 / 212；
2. 全书 451 个习题标签唯一；
3. 所有 `\includegraphics` 引用存在；
4. 无 TODO、待补、“见原书答案”等占位文字；
5. `git diff --check` 与 secret scan 通过；
6. TeXPage 日志无 error，再检查 Missing character、Overfull 与页面视觉。

`build/`、扫描中间页、OCR 缓存、临时上传 ZIP 和本地编译环境均不进入 Git。
