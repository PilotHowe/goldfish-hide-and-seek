# 小金鱼躲猫猫 🐟 Goldfish Hide and Seek

**花店里有一朵玫瑰，长出了小尾巴。你找到了吗？**

![花店里的找一找游戏，花架上摆着郁金香、雏菊和向日葵，一条粉色小金鱼藏在花丛里](assets/style-ref-flowershop.jpg)

<details>
<summary>💡 给我一点提示</summary>

找找画面右边用牛皮纸包起来的花束。哪一朵花在看你？

</details>

<details>
<summary>👀 揭晓答案</summary>

就在红玫瑰中间！从花束左下方那朵浅粉色玫瑰往右上看一点，能看见一条朝右游的小金鱼。

</details>

## 把孩子今天去过的地方，变成今晚的找找书

**小金鱼躲猫猫** 是一个帮你创作亲子找找图的 AI Skill。告诉它一个孩子熟悉的地方，它会设计几个藏身处，等你选好，再一页一页画出来。

比如今天过生日，蛋糕上的一颗樱桃悄悄换成了小金鱼。明天去摘草莓，它又钻进了竹篮。每一页都是同一条鱼，孩子可以凭那只小黑眼睛和两瓣尾巴认出它。

**[下载完整 Skill](https://github.com/PilotHowe/goldfish-hide-and-seek/archive/refs/heads/main.zip)** · [查看创作规则](SKILL.md) · [翻阅场景创作笔记](references/风格经验.md)

## 再玩一页

这次换孩子当出题人。让孩子先偷偷找到小金鱼，再给大人一个提示，不能用手指哦。

![大象、斑马和长颈鹿在草原上，小金鱼也来凑热闹了](assets/style-ref-savanna.jpg)

<details>
<summary>找不到？听听大象怎么说</summary>

“我把鼻子举得高高的，可不是为了摘树叶呀。”

</details>

还有两页可以直接玩。去[荷塘](assets/style-ref-pond.jpg)找一找，再去[鱼店](assets/style-ref-fishshop.jpg)试试。当满屋子都是鱼，你还能认出它吗？

## 做你的第一本找找书

在支持本地 Skill、图像生成和运行 Python 脚本的 AI 助手中使用。下面以 Codex 为例。

1. 下载并解压上面的 ZIP，把含有 `SKILL.md` 的文件夹改名为 `goldfish-hide-and-seek`，连同里面的素材和脚本一起放进 `~/.codex/skills/`。Windows 对应目录是 `%USERPROFILE%\.codex\skills\`。
2. 确认助手能使用图像生成工具，并在运行脚本的 Python 环境中安装图像处理库 Pillow，命令为 `python -m pip install Pillow`。
3. 重启 Codex，开一个新对话，试试下面这段话。

> 用 $goldfish-hide-and-seek 做一本《小金鱼去赶集》。请设计水果摊、花摊、点心铺和玩具摊四页，从容易到难。先告诉我每页小金鱼会替代什么，等我选好再画。第一张图做好后先停一下，我想和孩子一起试试。

想让下一页更有意思？可以这样接着说。

- **孩子一下就找到了** → “让小金鱼再小一点，躲在几颗差不多大的红果子中间，露出尾巴。”
- **孩子有点着急了** → “这一页少放几样东西，让小金鱼露出整张脸。”
- **孩子想自己出题** → “下一页听孩子的，他说小金鱼要扮成雨靴上的一个圆点。”

## 为什么每次都能认出它？

助手先画一张没有小金鱼的场景，再用[合成脚本](scripts/paste_fish.py)把[同一张透明底金鱼图](assets/goldfish-cutout.png)放进选好的位置。你可以反复调整大小、角度和位置，不用每次都重画整张图。

每页完成后，助手会请你打 1 到 10 分，并把反馈写进本地的风格笔记。下次创作时，它会参考哪些藏法受欢迎、哪些太容易被发现。

<details>
<summary>已有自己的插画？可以直接用脚本藏一条鱼</summary>

在项目根目录放一张名为 `scene.png` 的底图，运行下面的命令。

```bash
python scripts/paste_fish.py --base scene.png --x 420 --y 520 --width 70 --rotate -8 --out result.png
```

坐标从图片左上角开始计算，向右为 x，向下为 y。这里把鱼的中心放在 (420, 520)，宽度设为 70 像素。请按你的图片尺寸和藏身处调整参数。脚本只负责合成，需要你提供底图。

</details>

## 下一站去哪儿？

欢迎在 [Issues](https://github.com/PilotHowe/goldfish-hide-and-seek/issues) 留一道谜题。写下场景和一句线索，先别说答案。

> 「小金鱼去了洗衣房。今天晾起来的袜子里，有一只会眨眼睛。」

---

本项目的玩法灵感来自五味太郎的绘本《小金鱼逃走了》，是独立创作的非官方项目。仓库中的场景图用于展示玩法。公开转载或商用前，请先确认相关素材的使用权。
