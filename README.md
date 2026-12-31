# 跨年烟花 · 2026 → 2027

一个手机竖屏的跨年小页面：快闪开场 → 拍飞期末 boss → 夜空倒数 + 烟花 → 零点「2027 新年快乐」→ 手绘明信片结尾。写给子卿，2026.12.31。

- 线上地址：https://luhuyi.github.io/ny2027/ （部署后生效）
- 单文件、零外部请求：`index.html` 约 446KB，图片（两枚抠好的动漫小人 + 手绘合照）都以 base64 内嵌；直接双击也能完整运行（声音需先点「点一下 · 开始跨年」）。

## 体验流程

1. **封面**：夜空、月亮、城市剪影（钟楼时钟走真实时间），两个小人从屏幕下沿探头。
2. **点「点一下 · 开始跨年」**：解锁声音，欢快 128BPM 配乐起；两人升到山坡上。
3. **快闪**：`2026` → `期末周？` `ddl？` `论文？` `早八？` 印章式大字（约 4 秒）。
4. **拍飞期末 boss**：四个圆形 boss 在夜空中晃，点一个碎一个（+1、「拍飞！」、彩纸、音效）；全清 →「全部击败！」；不点也会在 6.8 秒后「烟花清场」，不会卡住。
5. **「今晚，先跨年！」** → 进入主场景：顶部实时倒数到 2027-01-01 00:00（北京时间）；轻点夜空任何位置放烟花（6 种花型：牡丹/菊花/圆环/双层/爱心/垂柳/碎金）；点两个小人会跳起来、冒气泡（「冲鸭♡」「新年快乐♡」）和爱心音符；偶尔自己放烟花、小人偶尔自己蹦。
6. **零点**：配乐交叉淡入成 76BPM 八音盒 + 柔和铺底；「2027 新年快乐」弹出、烟花齐放、两人靠在一起冒爱心。
7. **约 4.3 秒后**：咔嚓一声，奶白色手绘明信片从底部滑上来——左边是那张蜡笔风合照（"今天也要开心鸭！"），右边是新年的几句话，两人从明信片后面探出头；「再看一遍」可重播结尾。
8. 若在零点之后才打开：点开始后直接进零点结局（不再播快闪）。

## 改文案

所有文字集中在 `src/index.template.html` 里的 `COPY` 常量：

- `her` / `me`：称呼与落款
- `introDate` / `introSub` / `introCta`：封面
- `flash`：快闪卡片（`v` 决定配色，`stamp:true` 是印章款）
- `bosses` / `bossHint`：期末 boss 与提示语
- `dayTag` / `hint` / `cdLabel`：场景里的三行小字
- `letter`：明信片正文（`lines` 每行尽量 ≤13 字，320px 小屏才不折行）、`sign`
- `bubblesHim` / `bubblesHer`：点两人时的气泡

改完运行：

```bash
python tools/build.py   # src/index.template.html + assets -> index.html（内嵌图片）
bash tools/verify.sh    # 无头 Chrome 跑 5 组 ?selftest=1 用例
```

## 替换图片

- `tools/cutout.py`：从 `assets/him.jpg`、`assets/her.jpg` 用 GrabCut 抠出透明人物 → `assets/cut_him.png`、`cut_her.png`
- `tools/build_assets.py`：导出 webp 与手绘合照裁剪 `assets/duo_crop.jpg`
- 注意：原始人像照片（`assets/*.jpg` 原图）不进 git 仓库，只在本地。

## 调试参数

- `?demo=intro|flash|boss|show|finale|card`：直接摆好某阶段（截屏用）
- `?now=2027-01-01T00:00:30%2B08:00`：覆盖当前时间（测倒数/零点）
- `?reduce=1`：低动效（也尊重系统 `prefers-reduced-motion`）
- `?selftest=1`：页面内自检，标题输出 `SELFTEST PASS n/m`
- `?demo=finale&selftest=1`：验证零点 4.3 秒后自动翻出明信片
- `?demo=boss&selftest=1`：验证拍完 4 个 boss 进入主场景

## 部署

1. GitHub 新建 **public** 仓库 `ny2027`（不要勾选 README）。
2. 推送：

```bash
export GIT_SSH_COMMAND='ssh -F "C:/Users/陆宝丽/.ssh/config" -i "C:/Users/陆宝丽/.ssh/id_ed25519" -o UserKnownHostsFile="C:/Users/陆宝丽/.ssh/known_hosts"'
git remote add origin git@github.com:luhuyi/ny2027.git
git push -u origin main
```

3. 仓库 Settings → Pages → Source: `Deploy from a branch` → `main` / `/ (root)` → Save，等 1 分钟左右。

## 说明

- 页面公开（已加 `noindex` 不希望被搜索引擎收录），拿到链接的人都能访问；不收集任何数据。
- 配乐与音效全部 WebAudio 现场合成，不加载外部文件、无版权问题：A 段 C–G–Am–F 128BPM 拨弦+鼓点+主旋律；B 段 C–Am–F–G 76BPM 八音盒+铺底。
- 微信内：AudioContext 只在「点一下 · 开始跨年」的真实手势里创建/恢复；建议竖屏。若微信里页面字体偏细，是系统衬线字体回退所致，不影响功能。
- 原绘画像由美图秀秀 AI 动漫生成，抠图后用于本页；请勿外传原图。
