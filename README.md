# 哈基米鼠鼠 · Hajimi Codex Pet

一个为 Codex / ChatGPT Work 设计的非官方动画桌宠。哈基米鼠鼠陪你写代码：空闲和等待时循环拍手、跳舞、收势。

![动作预览](Hajimi-Codex-Loop-Preview.gif)

## 下载

- [下载 ZIP 安装包（v1.1）](Hajimi-Codex-Loop.zip?raw=true)
- 安装包只包含宠物清单和 WebP 精灵图，不需要运行任何 EXE，也不需要安装 Python。
- 适用于支持本地自定义 Pets 的 Codex 桌面客户端。实际可用性取决于客户端版本。

## 安装（Windows）

1. 下载并解压 ZIP。
2. 在文件资源管理器地址栏输入 `%USERPROFILE%\.codex\pets` 并打开；若没有 pets 目录，可自行创建。
3. 把解压后的 `hajimi-shushu` 文件夹放入该目录。如果已安装旧版，请先备份旧文件夹。
4. 打开 Codex / ChatGPT Work 的设置 → Pets（伙伴），刷新并选择 **哈基米鼠鼠**。

最终文件结构：

```text
%USERPROFILE%\.codex\pets\hajimi-shushu\
    pet.json
    spritesheet.webp
```

如果改过 CODEX_HOME，使用实际的 Codex 配置目录下的 pets 子目录。注意不要多套一层压缩包目录。

## 使用与特点

- idle 与 waiting 状态循环播放拍手、跳舞、收势。
- 其余七种原生状态保留原动作。
- 当前原生宠物格式限制了每个状态的帧数；idle 和 waiting 各 6 帧，预览仅展示这两个动作。
- 不支持把任意鼠标点击绑定到自定义跳舞动作。实际动画速度、状态切换与展示由客户端控制。
- 如果桌宠不动，确认已刷新并选中它，且客户端没有开启减少动态效果（Reduce Motion）。

[官方 Pets 使用说明](https://learn.chatgpt.com/docs/pets)

## 开发与构建

ZIP 内的 `hajimi-shushu/` 是可直接安装的原生宠物包。 `build.py` 为生成此版本的工具脚本，需 Python 和 Pillow（支持 animated WebP）。

要从你本人有权使用的原始素材重建，将旧版宠物包 `Hajimi-Codex.zip` 和含原始透明动画 `Hajimi.webp` 的 `Hajimi-Windows.zip` 放入仓库根目录下的 `source/`（不随仓库提供），然后运行：

```bash
python -m pip install Pillow
python build.py
```

脚本只读取 ZIP 中的图像和 JSON，不执行其中的任何程序；输出到 `out/`。脚本中的采样索引和尺寸对应原版素材。

## 版权与致谢

非官方个人桌宠项目，与 OpenAI 无关联。动画参考：[原视频（抖音）](https://www.iesdouyin.com/share/video/7715138253686945769/?region=CN)。

构建脚本按 MIT 许可开源；第三方角色、动画、素材及衍生图像不包含在该许可的授权范围内，其权利归相应权利人。请勿将本项目的代码许可误认为第三方素材的授权。
