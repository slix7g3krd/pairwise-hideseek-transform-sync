# pairwise-hideseek-transform-sync

## 领域

游戏、图形与多媒体

## 主题

非对称躲猫猫变身

## 说明

冷却统一时钟、碰撞切换完成门、材质引用计数。

初始状态下 `game/hideseek.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
