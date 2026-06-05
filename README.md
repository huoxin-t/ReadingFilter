# Reading Overlay

Reading Overlay 是一个用于 Windows 的阅读辅助工具。

在阅读 PDF、电子书或网页时，用户可以创建一个半透明彩色覆盖层，自由调整其颜色、透明度、大小和位置，从而获得更加舒适的阅读体验。

这个项目源于一次偶然的发现：部分 ADHD、阅读障碍（Dyslexia）以及视觉压力较大的用户，会通过彩色阅读滤镜来改善阅读舒适度和专注度。然而市面上的相关工具往往较为复杂或价格较高，因此开发了这个简单、轻量且开源的替代方案。

希望它能够帮助更多需要阅读辅助工具的人。

## Features

- Windows 桌面悬浮窗口
- 始终置顶
- 半透明彩色覆盖层
- 可自由拖动位置
- 可自由调整大小
- 支持黄色、蓝色、绿色、粉色
- 支持 0% 到 100% 透明度调节
- 左上角打开设置
- 右上角关闭窗口
- 无需联网
- 无需登录
- 无需数据库
- 无需额外前端框架

## Download

如果你只是想使用这个工具，可以直接下载 Release 中的 `ReadingFilter.exe`。

1. 打开本项目的 GitHub Releases 页面。
2. 下载最新版本中的 `ReadingFilter.exe`。
3. 双击运行。

注意：这是一个未签名的开源小工具，Windows 可能会显示安全提醒。如果你信任本项目，可以选择继续运行。

## Usage

- 拖动顶部空白区域：移动覆盖层位置
- 拖动窗口边缘或角落：调整覆盖层大小
- 点击左上角 `调`：打开颜色和透明度设置
- 在设置窗口点击 `确认`：应用修改
- 点击右上角 `×`：关闭程序

## Run From Source

需要安装 Python 3。

```powershell
python reading_filter.py
```

如果你的电脑上 `python` 命令不可用，可以试试：

```powershell
py reading_filter.py
```

## Build

本项目使用 PyInstaller 打包。

安装 PyInstaller：

```powershell
pip install pyinstaller
```

打包为单个 Windows exe：

```powershell
python -m PyInstaller --onefile --windowed --name ReadingFilter reading_filter.py
```

打包完成后，生成文件通常位于：

```text
dist/ReadingFilter.exe
```

如果在 Windows 上遇到 `EndUpdateResourceW` 或 `拒绝访问` 之类的问题，可以尝试在系统临时目录中打包，或者关闭可能正在扫描/占用 exe 的安全软件后重试。

## Fork And Contribute

欢迎 Fork 本项目并进行二次开发。

基本步骤：

1. 点击 GitHub 页面右上角的 `Fork`。
2. 将 Fork 后的仓库克隆到本地：

```powershell
git clone https://github.com/your-name/your-repo-name.git
```

3. 进入项目目录：

```powershell
cd your-repo-name
```

4. 修改代码并测试：

```powershell
python reading_filter.py
```

5. 提交你的修改：

```powershell
git add .
git commit -m "Improve reading overlay"
git push
```

6. 如果希望合并回原项目，可以在 GitHub 上创建 Pull Request。

## Project Structure

```text
reading_filter.py     Main application source code
README.md             Project documentation
```

## Notes

- 本工具只是阅读辅助工具，不提供医学诊断或治疗建议。
- 不同用户对颜色和透明度的舒适度不同，请根据自己的感受调整。
- 透明度设为 0% 时窗口会完全不可见，但程序仍在运行，可以从任务栏重新选中窗口，或使用 `Alt + F4` 关闭。

## License

You can add an open-source license such as MIT License if you want others to freely use, modify, and redistribute this project.
