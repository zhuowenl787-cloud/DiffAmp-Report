# 交接文档 · 模拟电子技术基础课程设计报告（差分放大电路）

> 本文件用于把「差分放大电路」课设报告的全部文件、路径、编译方式与数据来源交接给新对话/新协作者。
> 上传 GitHub 时，**整个 `kc_report/` 目录即可作为一个仓库**。

---

## 0. 一句话说明

一份 11 页的 LaTeX 课设报告（《模拟电子技术基础》课程设计），
题目为「带恒流源的差分放大电路」，含封面、目录、公式推导、电路图、仿真曲线与指标汇总表；
源文件为 `main.tex`，编译产物为同名 PDF。

---

## 1. 交付物清单

| 文件 | 说明 | 大小 |
|---|---|---|
| `report/main.tex` | 报告正文源文件（唯一主文件，改这一个即可） | 19 KB |
| `report/main.pdf` | 编译产物（11 页，A4） | 637 KB |
| `tools/figs_cn.py` | 由 LTspice raw 数据生成报告中三张插图的 Python 脚本 | 5.4 KB |
| `img/logo.png` | 封面校徽（从学院模板裁切） | 97 KB |
| `img/sch.png` | Figure 2.1 电路原理图（由 `src/diff_amp_sch.tex` 编译） | 43 KB |
| `img/tran.png` | Figure 3.1 瞬态波形（20 mV 输入 → 1.11 V 输出） | 146 KB |
| `img/bode.png` | Figure 3.2 幅频特性与共模抑制比 | 95 KB |
| `img/control.png` | Figure 3.3 增益控制特性（V_ctrl 扫描） | 78 KB |
| `src/diff_amp_sch.tex` | 电路原理图的 CircuiTikZ 源文件 | 2.8 KB |
| `sim/*.cir` | 7 个 LTspice 网表（交流、共模、差模、输入电阻、瞬态、负载、V_ctrl 扫描） | 各 < 1 KB |
| `docs/HANDOFF.md` | 本文件 | — |

---

## 2. 目录结构

```
kc_report/
├── README.md               ← 仓库首页
├── .gitignore
├── report/
│   ├── main.tex            ← 报告主文件
│   └── main.pdf            ← 编译产物（11 页）
├── docs/
│   └── HANDOFF.md          ← 本文件
├── tools/
│   └── figs_cn.py          ← 插图生成脚本
├── img/                    ← 报告用图
│   ├── logo.png / sch.png / tran.png / bode.png / control.png
├── sim/                    ← LTspice 网表（可重跑）
│   ├── asdrawn_diff.cir    差模增益
│   ├── asdrawn_ad.cir      单端增益
│   ├── asdrawn_cm.cir      共模增益
│   ├── asdrawn_rid.cir     差模输入电阻（注入电流法）
│   ├── asdrawn_tran.cir    瞬态与 THD
│   ├── asdrawn_rl.cir      带 3.3 kΩ 负载
│   └── vga_sweep.cir       V_ctrl 扫描
└── src/
    └── diff_amp_sch.tex    CircuiTikZ 原理图源码
```

---

## 3. 编译与复现

### 3.1 环境

| 组件 | 版本 / 位置 |
|---|---|
| TeX 发行版 | MiKTeX 26.5（Windows），需 `xelatex` |
| 中文字体 | 使用 `fontset=windows`（调用系统「宋体/黑体」） |
| 依赖宏包 | ctexart、geometry、graphicx、amsmath、booktabs、caption、float、fancyhdr、titlesec、enumitem、array、setspace |
| 图片工具 | `pdftoppm`（poppler，MiKTeX 自带） |
| 仿真 | LTspice `D:\LTspice\LT\LTspice.exe` |
| 数据处理 | Python 3.11 + numpy + matplotlib（中文字体 SimHei） |

### 3.2 编译命令

```bash
cd report
xelatex main.tex
xelatex main.tex     # 第二遍刷新目录与交叉引用
```

> **必须跑两遍**，否则目录页码、`Figure/Table` 交叉引用会显示 `??`。

### 3.3 常见报错

| 现象 | 原因 | 处理 |
|---|---|---|
| `I can't write on file 'main.pdf'` | PDF 正被 WPS / Edge 打开 | 关闭预览窗口，或加 `-jobname=main2` 输出到别的名字 |
| 中文变成空白/豆腐块 | 没装 ctex 或用了 pdflatex | 必须 `xelatex`，且文档类为 `ctexart` |
| 图中「kΩ」的 Ω 丢失 | 写成 `\mathrm{k\Omega}` | 改为 `\mathrm{k}\Omega` |
| 目录页码与实际不符 | 只编译了一遍 | 再跑一遍 `xelatex` |

---

## 4. 插图生成链

| 报告中的图 | PNG | 生成方式 | 数据来源 |
|---|---|---|---|
| Figure 2.1 电路图 | `img/sch.png` | `xelatex src/diff_amp_sch.tex` → `pdftoppm -r 220 -png -singlefile` | 手工绘制（CircuiTikZ） |
| Figure 3.1 瞬态 | `img/tran.png` | `python tools/figs_cn.py` | `../diff_amp/asdrawn_tran.raw` |
| Figure 3.2 幅频/CMRR | `img/bode.png` | 同上 | `../diff_amp/asdrawn_ad.raw`、`asdrawn_cm.raw` |
| Figure 3.3 增益控制 | `img/control.png` | 同上 | `../diff_amp/vga_sweep.raw` |

> `tools/figs_cn.py` 从环境变量 `LTSPICE_RAW` 读取 `.raw` 所在目录（默认 `../diff_amp`）。
> 仓库内不含 `.raw` 数据（`asdrawn_tran.raw` 单文件约 9 MB），需要先用 `sim/*.cir` 重跑：
> `LTspice.exe -b -ascii asdrawn_tran.cir`，然后
> `set LTSPICE_RAW=<raw目录> && python tools/figs_cn.py`。

---

## 5. 电路方案与关键数据（写报告时用到的数）

**电路**：±12 V 供电，Q1/Q2 为 2N2222 差分对（Q1 基极接地，Q2 基极接输入），
R1 = R2 = 10 kΩ 集电极负载，R4 = 20 kΩ 接在两集电极之间，
Q3/Q4 构成 1:1 镜像恒流源（IEE = 1.24 mA），Q5（2N2907）+ R3（10 kΩ）提供参考电流，
V_ctrl 接地时参考电流最大。

| 参数 | 仿真值 |
|---|---|
| I_C1 = I_C2 | 0.62 mA |
| I_EE | 1.24 mA |
| V_C1 = V_C2 | 5.84 V |
| V_E | −0.64 V |
| V_CE | 6.48 V |
| 差模增益 A_vd（单端 / 双端） | 57.4 / 114.8 |
| 共模增益 A_vc | 0.0548 |
| 共模抑制比 K_CMR | 60.4 dB |
| 差模输入电阻 R_id | 17.84 kΩ |
| 总谐波失真 THD | 1.08 %（20 mV、1 kHz） |
| 带 3.3 kΩ 负载时单端增益 | 17.6（题目要求 >15，勉强达标） |

---

## 6. 报告结构（11 页）

1. **课程设计题目**：1.1 设计要求、1.2 仿真方案
2. **设计思路及详细实现**：2.1 三极管小信号模型（g_m、r_be、r_o）、
   2.2 差分放大器半电路分析（差模/共模/CMRR 公式推导）、
   2.3 电路方案与参数计算（电路结构、尾电流与静态工作点、指标核算）
3. **功能验证与仿真结果**：3.1 静态工作点、3.2 增益与 THD、3.3 幅频/相频/输入阻抗、
   3.4 共模抑制比、3.5 增益控制特性、3.6 指标汇总
4. **心得与体会**

---

## 7. 已知问题与注意事项

1. **报告只对单端输出**：题目要求「单端输入-单端输出」，双端增益 114.8 仅作参考写入正文。
2. **带载增益敏感**：3.3 kΩ 负载时单端增益掉到 17.6，正文里已说明 R4 与负载的并联关系。
3. **PDF 被占用**：Windows 下 WPS/Edge 会锁文件，覆盖前先关窗口。
4. **图片是中文标注版**：`img/*.png` 由 `tools/figs_cn.py` 生成。
5. **人名与学号默认留空**：`report/main.tex` 顶部五个宏（`\stuID`、`\stuName`、`\stuClass`、`\stuTeacher`、`\stuTitle`）控制封面与页眉，填上即可。

---

## 8. 待办 / 可改进

- [ ] 若老师要求双端输出，需补充 R_L 接在两集电极之间的接法与对应数据。
- [ ] 可补一节「误差分析」：手算 16.7 kΩ vs 仿真 17.84 kΩ 的偏差来源。
- [ ] 仓库可加 GitHub Actions（`xu-cheng/latex-action`）自动编译 PDF。

---

## 9. 上传 GitHub

```bash
cd kc_report
git init -b main
git add .
git commit -m "模电课设报告：差分放大电路"
git remote add origin <你的仓库地址>
git push -u origin main
```

`.gitignore` 已忽略 `*.aux`、`*.log`、`*.toc`、`*.out`、`__pycache__` 等中间文件。
`report/main.pdf` 只有 637 KB，直接提交，方便在线预览。

---

*文档生成时间：2026-12-08（2026-12-08 整理仓库结构后同步更新）*
