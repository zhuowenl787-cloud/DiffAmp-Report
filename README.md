# 模拟电子技术基础课程设计 · 差分放大电路

《模拟电子技术基础》课程设计报告（LaTeX / XeLaTeX），11 页。

- **题目**：带恒流源的、单端输入—单端输出的差分放大电路
- **指标**：±12 V 供电，$A_{vd} > 15$，$R_{id} > 10\ \mathrm{k\Omega}$，$K_{CMR} > 50\ \mathrm{dB}$
- **实测（仿真）**：$A_{vd} = 57.4$（单端）、$R_{id} = 17.84\ \mathrm{k\Omega}$、$K_{CMR} = 60.4\ \mathrm{dB}$、THD = 1.08 %

成品：[`report/main.pdf`](report/main.pdf)　源码：[`report/main.tex`](report/main.tex)

## 目录结构

```
kc_report/
├── README.md
├── report/
│   ├── main.tex            报告源文件（唯一主文件）
│   └── main.pdf            编译产物（11 页）
├── docs/
│   └── HANDOFF.md          交接文档：数据来源、编译坑、待办
├── tools/
│   └── figs_cn.py          由 LTspice raw 数据重绘三张插图
├── img/                    报告插图（校徽、原理图、瞬态、幅频、增益控制）
├── sim/                    7 个 LTspice 网表，可重跑仿真
└── src/
    └── diff_amp_sch.tex    原理图 CircuiTikZ 源码
```

## 编译

```bash
cd report
xelatex main.tex
xelatex main.tex    # 第二遍刷新目录与交叉引用
```

需要 MiKTeX（或 TeX Live）+ ctex 宏包，中文字体使用 `fontset=windows`。

## 更多

数据来源、插图生成链、常见报错与待办，见 [`docs/HANDOFF.md`](docs/HANDOFF.md)。
