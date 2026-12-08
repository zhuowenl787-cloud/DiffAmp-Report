# -*- coding: utf-8 -*-
"""课程设计报告插图：中文标注版（数据来自 diff_amp/*.raw）。"""
import re
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size'] = 10

RAW = os.environ.get('LTSPICE_RAW', os.path.join('..', 'diff_amp'))
OUT = os.path.join('img')


def read_ascii(path):
    txt = open(path, encoding='latin-1').read()
    hdr = txt[:txt.index('Values:')]
    nv = int(re.search(r'No\. Variables:\s*(\d+)', hdr).group(1))
    names = [m.group(2) for m in re.finditer(r'\n\s*(\d+)\s+([^\t\r\n]+)\t', hdr)][:nv]
    body = txt[txt.index('Values:') + 7:]
    if 'complex' in hdr:
        toks = re.findall(r'([-+0-9.eE]+),([-+0-9.eE]+)', body)
        a = np.array([float(x) + 1j * float(y) for x, y in toks]).reshape(-1, nv)
    else:
        vals = []
        for line in body.splitlines():
            line = re.sub(r'^\s*\d+\t+', '', line).strip()
            if line:
                vals.extend(float(t) for t in line.split())
        a = np.array(vals).reshape(-1, nv)
    return names, a


# ------------------------------------------------------------------ Bode
n, a = read_ascii(os.path.join(RAW, 'asdrawn_ad.raw'))
f = a[:, 0].real
ad = np.abs(a[:, n.index('V(c2)')])
n2, c = read_ascii(os.path.join(RAW, 'asdrawn_cm.raw'))
acm = np.abs(c[:, n2.index('V(c2)')])
cmrr = 20 * np.log10(ad / acm)

fig, (ax, ax2) = plt.subplots(2, 1, figsize=(9.2, 6.2), sharex=True,
                              gridspec_kw={'height_ratios': [1.5, 1],
                                           'hspace': 0.08})
ax.semilogx(f, 20 * np.log10(ad), color='#1a4f8a', lw=2.4,
            label=r'幅频特性 $A_v$（单端输入、单端输出）')
ax.axvline(1e3, color='0.55', lw=1.0, ls='--')
av1k = np.interp(1e3, f, ad)
ax.plot([1e3], [20 * np.log10(av1k)], 'o', ms=6,
        mfc='white', mec='#1a4f8a', mew=1.6, zorder=5)
ax.annotate('1 kHz：%.1f 倍（%.1f dB）' % (av1k, 20 * np.log10(av1k)),
            (1e3, 20 * np.log10(av1k)),
            textcoords='offset points', xytext=(8, -18), fontsize=9,
            color='#1a4f8a')
ax.set_ylabel('增益 / dB')
ax.set_ylim(-12, 42)
ax.grid(True, which='both', alpha=0.22, lw=0.6)
ax.legend(loc='lower left', fontsize=9, framealpha=0.9)
ax.set_title(r'差分放大器交流特性（$V_{ctrl}=0$，最大增益）', fontsize=12)

ax2.semilogx(f, cmrr, color='#2e7d32', lw=2.0)
ax2.axvline(1e3, color='0.55', lw=1.0, ls='--')
kv = np.interp(1e3, f, cmrr)
ax2.plot([1e3], [kv], 'o', ms=6, mfc='white', mec='#2e7d32', mew=1.6, zorder=5)
ax2.annotate('1 kHz：%.1f dB' % kv, (1e3, kv), textcoords='offset points',
             xytext=(8, 8), fontsize=9, color='#2e7d32')
ax2.axhline(50, color='#c62828', lw=1.0, ls='--')
ax2.text(12, 51.2, '指标 50 dB', color='#c62828', fontsize=8.5)
ax2.set_ylabel('共模抑制比 / dB')
ax2.set_xlabel('频率 / Hz')
ax2.set_xlim(10, 1e7)
ax2.set_ylim(30, 85)
ax2.grid(True, which='both', alpha=0.22, lw=0.6)

fig.savefig(os.path.join(OUT, 'bode.png'), dpi=200, bbox_inches='tight')
plt.close(fig)

# ------------------------------------------------------- Vctrl control curve
nv, va = read_ascii(os.path.join(RAW, 'vga_sweep.raw'))
vc = va[:, 0].real
g = np.abs(va[:, nv.index('V(c2)')])

fig, ax = plt.subplots(figsize=(7.4, 4.6))
ax.plot(vc, g, color='#1a4f8a', lw=2.4)
ax.plot([0], [g[0]], 'o', ms=8, mfc='#c62828', mec='#c62828', zorder=5)
ax.text(4.6, 57.0, '基极接地：$V_{ctrl}=0$\n$A_v$ = %.1f（最大）' % g[0],
        fontsize=9, color='#c62828', va='top')
ax.axhline(15, color='#2e7d32', lw=1.0, ls='--')
ax.text(6.2, 16.4, '指标 $A_v>15$', color='#2e7d32', fontsize=9)
ax.set_xlabel('控制电压 $V_{ctrl}$ / V')
ax.set_ylabel('电压增益 $A_v$（1 kHz）')
ax.set_xlim(-0.2, 11.4)
ax.set_ylim(0, 62)
ax.grid(True, alpha=0.25, lw=0.6)
ax.set_title('增益控制特性（$f=1$ kHz）', fontsize=12)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'control.png'), dpi=200, bbox_inches='tight')
plt.close(fig)

# ------------------------------------------------------------- transient
tn, ta = read_ascii(os.path.join(RAW, 'asdrawn_tran.raw'))
t = ta[:, 0] + 5e-3
vin = ta[:, tn.index('V(b2)')]
vout = ta[:, tn.index('V(c2)')]
sel = t >= 8e-3

fig, ax = plt.subplots(figsize=(9.2, 4.6))
ax.plot(t[sel] * 1e3, vin[sel] * 1e3, lw=1.6, color='#6b7e8f',
        label=r'$v_i$（20 mV，1 kHz）')
ax.set_xlabel('时间 / ms')
ax.set_ylabel(r'$v_i$ / mV', color='#6b7e8f')
ax.tick_params(axis='y', labelcolor='#6b7e8f')
ax.set_ylim(-30, 30)

ax2 = ax.twinx()
ax2.plot(t[sel] * 1e3, vout[sel], lw=2.2, color='#1a4f8a',
         label=r'$v_o$（1.11 V，反相）')
ax2.set_ylabel(r'$v_o$ / V', color='#1a4f8a')
ax2.tick_params(axis='y', labelcolor='#1a4f8a')
ax2.set_ylim(4.4, 7.3)
ax2.axhline(5.842, color='0.55', lw=0.8, ls=':')
ax2.text(8.03, 4.47, r'$V_{C2}=5.84$ V（直流）', fontsize=8, color='0.4')

ax.set_xlim(8, 10)
ax.grid(True, alpha=0.25, lw=0.6)
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, loc='upper center', ncol=2, fontsize=9,
          framealpha=0.95)
ax.set_title('瞬态响应（$V_{ctrl}=0$）：增益 55.5，THD 1.08 %', fontsize=12)
fig.tight_layout()
fig.savefig(os.path.join(OUT, 'tran.png'), dpi=200, bbox_inches='tight')
plt.close(fig)

print('done: gain@1k=%.1f  CMRR@1k=%.1f dB' % (av1k, kv))
