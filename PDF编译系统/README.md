# 从干净目录编译

在仓库根目录运行。首卷只用 CPU，环境需要 Python 3.10+、ReportLab、pypdf 6.x、XeLaTeX（ctex、amsmath、fancyhdr、adjustbox、TikZ、bookmark 等）及 rsvg-convert。通读版网页还需要 Pandoc。预览和海报转换用 Poppler。

本版使用 simsun.ttf 与 simhei.ttf，不分发系统字体。默认查找用户目录下的 Library/Fonts，也可以设置 CJK_FONT_DIR 指向这两个文件所在的本机目录。Fontconfig 应能识别 SimHei。SVG 后备字体为 Noto Sans CJK SC。换排版字体时需同步检查 src/previous/tracks/pre、tools/plates.py 等的文件名与文字宽度。阅读成品无需安装这些依赖。

~~~sh
python3 -m pip install -r requirements.txt
python3 tools/check36.py
python3 交互式实验/reproduce.py
bash PDF编译系统/编译.sh sample
bash PDF编译系统/编译.sh full
python3 tools/illustrated.py
~~~

输出在 build/editions。两轮共用 build/vol，依次运行。脚本先生成 Mermaid、SVG 和矢量图，再将章稿转成 XeLaTeX，编译两遍，添加许可附件，检查页码、跳转与字体日志。没有联网发布步骤。

四页看图题输出为 Illustrated-Atlas.pdf。如需制作更小的在线全卷，可在 full 构建完成后运行 bash tools/webbook.sh。它使用 ImageMagick 7 单独压缩八张情境与人物插画，保留矢量图、公式与原稿。

## 源文件

- tools/volume.py 排版并生成书签。前后页在 frontmap.py、endvol.py、sampleend.py。改页序时同步更新 page0 和 checkvol.py 的版次基线。
- tools/book.py、tools/make.sh、tools/common.py 负责通读本。从公开仓库构建时先建 release/media 与 build，将 media 中的 fire.jpg、series.jpg 复制到 release/media，再运行 bash tools/make.sh。
- python3 tools/web.py --pdf 生成 release/index.html。需预先创建 release 目录。tools/readme.py --pdf 同步入口。先用 mkdir -p dist build 创建输出目录。tools/atlas.py 和 poster.py 负责通读版总图与分享图。若要重建分享图，先将 media/graduation.webp 放到 assets/graduation.webp。该图不在项目授权范围内。
- tools/testlabs.cjs 是可选的浏览器测试，依赖 Node、Playwright 和可启动的测试浏览器。可用 TEST_BROWSER 指定可执行文件。不装浏览器也能复算图表。

不同系统输出的 PDF 时间戳、对象编号和压缩率可能变化。以章节、数字、数学排版、导航和可读性验收。
