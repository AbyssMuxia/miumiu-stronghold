# 缪缪·卫戍助手 v1.9.5｜缪尔赛思主题与标识统一

## 更新内容

### 修改

- 内部标识由 `Hongxue` 统一改为 `Miumiu`：程序集名改为 `MiumiuCompanion` / `MiumiuCompanion.Core`，启动器项目目录改为 `src/MiumiuCompanion.Launcher`，主程序改为 **MiumiuCompanion.exe**（仍保留 `ASPAssistant.App.exe` 以兼容旧版自动更新和已有快捷方式）。
- 界面统一为《明日方舟》缪尔赛思配色：浅米白底、苔绿主色、金色点缀、水青强调，提供日间与夜间两套主题；原可露希尔、终端、乌萨斯的六套配色已删除。
- 设置页移除“侧栏外观跟随模式主题”和配色选择，只保留日间 / 夜间切换；“模式主题”仅用于商店识别，不再影响外观。
- 应用图标更换为缪尔赛思水环徽章，窗口标题栏、托盘与侧栏品牌图同步更新。

### 兼容性

- 配置目录改为 `%APPDATA%\MiumiuCompanion`。首次启动会自动接管旧目录 `%APPDATA%\HongxueCompanion` 与更早的 `%APPDATA%\ASPAssistant`，旧目录只读保留，无需手动复制。
- v1.9.4 及更早版本的更新器白名单只认旧 exe 名，无法自动升级到本版本，需要手动下载完整安装包；从本版本起恢复自动更新。

## 下载与使用

- 从 [Releases](https://github.com/AbyssMuxia/miumiu-stronghold/releases) 的 Assets 下载以 `-win-x64.zip` 结尾的 Windows 包；`Source code` 为源码。
- 适用于 Windows 10／11 x64，完整解压后双击根目录 **MiumiuCompanion.exe**，无需另装 .NET。请保留完整的 **app** 文件夹。
- 更新前请完全退出旧辅助（包括托盘）。个人配置、阵容和追踪数据的保存路径见上方兼容性说明。
- 同时提供 **SHA256SUMS.txt** 和 **PACKAGE-MANIFEST.txt**，用于核对下载文件及包内容。

包内保留 `LICENSE`、`LICENSE.upstream`、`NOTICE`；第三方依赖和游戏资源保留各自的许可与权利。
