
# OneMore

**A tool contains some useful tools. More than one!**

OneMore 是一个基于 PyQt6 的 Windows 桌面工具箱，整合 Android、Qualcomm 和 MediaTek 开发与调试工具，并通过内置插件市场按需安装和管理工具。

## 来源与致谢

本项目 fork 自 [https://github.com/miniLQ/onemore](https://github.com/miniLQ/onemore)。

感谢原项目作者 [miniLQ](https://github.com/miniLQ) 的开源工作和项目基础。

## 功能

- 集成 Android 镜像、Ramdump、Minidump、日志和崩溃分析等工具
- 提供 Qualcomm 与 MediaTek 等平台的插件，工具可通过插件市场按需安装、更新或卸载
- 支持中英文界面及 Windows 桌面环境

## 运行

需要 Python 3.10 或更高版本。

```bash
pip install -r requirements.txt
python main.py
```

启动后，在插件市场浏览并安装需要的工具。部分插件依赖基础工具包（Tools），请先安装该工具包；安装或更新插件后，重启 OneMore 使其生效。

## 界面预览

### 高通工具列表

![OneMore 高通工具列表](docs/images/qualcomm-tools.png)

### Linux Ramdump Parser

![Linux Ramdump Parser 工具界面](docs/images/linux-ramdump-parser.png)

### 插件市场

![OneMore 插件市场](docs/images/plugin-market.png)

## 免责声明

1. 本项目仅供学习和技术交流使用，不得用于非法用途。
2. 本项目完全开源，不涉及任何加密算法，不得用于商业用途。
3. 本项目中集成的工具仅供学习和技术交流使用。如有侵权，请联系作者删除。
4. 本项目支持第三方作者进行二次开发，但请遵守相关法律法规，并注明原作者。
