---
name: pixel-npc-sprite-maker
description: >
  Turn one chunky-pixel concept into one NPC's engine sprite sheet. Snap the
  concept onto its own grid as the standing master, lock the silhouette that
  identifies them, and reject any pose that redraws it. Use when the user runs
  /pixel-npc-sprite-maker, or asks to derive NPC sprites, a character sheet, or
  pixel frames from one concept (概念图倒精灵, 像素 NPC, 一张概念出动作表).
  A shipped sheet is only the list of actions. For video-harvest of a sprite
  that is already native, use animate-sprites.
---

# Pixel NPC sprite maker

一个概念图只做这一个 NPC。别人的完成品只用来抄动作名单：走、蹲、跳、砍、受伤、倒。像素留在原作里。

脚本是本技能目录下的 `scripts/snap_npc.py`。下面用 `snap` 指它（即 `python3 "<skill-dir>/scripts/snap_npc.py"`）。

## 概念关

概念图必须已经是大格像素，平涂，一块纯色衬底，人物不贴边。把它交给 `snap apply --write-palette`，得到的那张就是 **master**，也是站立帧。不要再让图像模型把概念缩小，也不要换一张图当站立。

看着 master，指出一条去掉颜色仍然认得出的轮廓，并量出它的像素长度。大衣、围巾、剑、马尾这些类名不算，除非黑影本身就能把这个人和「站着的人」分开。指不出来，就改概念图，停在这一步，不要派生姿势。

完成：`locks.json` 里有四个数，回复里有这一句话——轮廓是什么、多长。

## 四把锁

对着 master 量，写进 lock，不要从提示词里猜：

- `head`：头的宽×高
- `hem`：从头顶到衣摆的行数
- `mark`：上一步那条轮廓的长度
- `thick`：武器或道具最细处的像素厚度

`snap lock MASTER -o locks.json --head WxH --hem N --mark N --thick N --note "..."`

直立帧的身高以 master 为准，差过 2 像素就不算同一个人。

## 姿势

每一帧都从 **master 那张文件** 改，只动四肢和道具的角度。衬底、格子大小、衣服的色块留在图里。改完执行：

```bash
snap apply POSE -o frames/name.png --palette palette.json
snap check frames/name.png --locks locks.json --palette palette.json --upright
```

蹲、跳、倒这些本来就会变矮的帧去掉 `--upright`。`check` 只保证调色板、透明通道和直立身高。头、衣摆、轮廓长度、道具粗细要和 master 并排看。锁变了的帧丢掉，回到 master 重改。形状还在、只是细高光被收成了描边色，可以按 master 的颜色把那一段涂回去。

一个动作如果看起来不是那个动作，就不放进那条动画。头发扬起但脚还在地上，不是起跳。

完成：每一张进表的帧都打印过 `PASS numbers`，并且你看过它和 master 的并排。丢掉的帧记下动了哪把锁。

## 装箱

写一份 manifest，交给 `snap pack MANIFEST -o out/`。格子、脚底和轴心由脚本算：轴心是躯干的中线，不是每帧包围盒的中心。着地帧踩同一行。脚离地的帧写 `lift`。刀光之类会超出身体的，在 manifest 里加 `pad_right` 或 `pad_top`，不要裁掉。

朝左是整格水平翻转。身上有不能翻的字或徽记时，另一面也从 master 改出来，不要用翻转。

显示只用最近邻。循环动作会各写出一张 gif。`atlas.json` 里的格子、轴心、调色板、毫秒就是引擎要的数。

完成：`pack` 打印 `PASS pack`，接触表 `sheet@2.png` 上没有一帧被格子切掉，走路或待机的 gif 能接回第一帧。

## manifest

```json
{
  "palette": "palette.json",
  "locks": "locks.json",
  "pad_right": 0,
  "frames": [
    {"name": "idle", "file": "frames/idle.png", "lift": 0},
    {"name": "jump", "file": "frames/jump.png", "lift": 18}
  ],
  "animations": [
    {"name": "walk", "frames": ["walk_a", "walk_b"], "loop": true, "ms": 130}
  ]
}
```

回复里写清那条轮廓，以及每张丢掉的帧动了哪把锁。
