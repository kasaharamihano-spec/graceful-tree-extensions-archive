# 补充论证 · 未重标号的长分支

这是英文准备稿第 5 节所用引理的中文整理，保留原稿的证明结构。它只用于标准 $G_t$ 和在计费后可通过整体取补、整臂置换或普通叶置换化为 $G_t$ 的目标。第 6 节的新构造会离开这个标准型。

**命题。** 用补记第 5 节的 $G_t$，设 $q\ge4$ 且 $2\le t\le q$。存在下一步当且仅当 $t<q$，此时唯一有序对为 $(2q+1,q+1)$。

## 固定基底

写 $U=4q+3+2t$ 为拟插入后的最大标签。旧根 $R$ 不在两个极端。若恰一个新点占极端，为得到边差 $U$，另一极端须在 $R$。若新点同时占两极，旧点全部加一，旧差最大 $U-2$，新内边差为 $U$，桥边差必须为 $U-1$，这也要求原根处在极端。故两极仍由 $B=0,A=U$ 持有。

由 $R<C<A$ 知 $R\le U-2$。差 $U-1$ 不能经过 $B$，只能由 $A$ 连到标签 1，故 $H=1$。标签 $U-1$ 属于 $C$ 或新点，不邻接 $H$。因此差 $U-2$ 不经过 $H$。$AB$ 差为 $U$，$AC$ 差至多为 3，除 $BR$ 外其他非中心边两端在 $[2,U-1]$。故 $R=U-2,C=U-1$。$H$ 也不与 $R$ 邻接，臂边两端在 $[2,U-2]$，差 $U-3$ 只能来自 $CD$，故 $D=2$。

## 约化与求和

令 $z=q+t,\ W=2z,\ K=U-3=W+2q$。根和支臂标签减 1 后，旧臂从新到旧为 $x_j=2q+2j,y_j=q+j$，其中 $0\le j<t$。两个新约化坐标满足 $2\le a<b<K$，中点为 $\alpha\in\{a,b\}$。对 $w$ 写 $h(w)=\mathbf1_{w\ge a}+\mathbf1_{w\ge b-1}$，记 $h_j=h(x_j),\,l_j=h(y_j)$，旧点变为 $X_j=x_j+h_j,Y_j=y_j+l_j$。消去中心恒等式中的基底项得

$$
 \{K-X_j,X_j-Y_j:0\le j<t\}\uplus\{K-\alpha,b-a\}
 =\{X_j,Y_j:0\le j<t\}\uplus\{a,b\}. \tag{1}
$$

利用 $\sum_j(x_j+2y_j)=t(K-2)$，两侧取和得

$$
 \alpha+2a=4q+4t-\sum h_j-2\sum l_j. \tag{2}
$$

旧臂相关各项都在 $[q,W]$，因为 $X_j,K-X_j\in[2q,W]$，且 $0\le h_j-l_j\le2$。若 $b>W$，左边只能由 $K-\alpha$ 给出 $b$。因 $2b>K$，必有 $\alpha=a,b=K-a$。

若 $a<q$，左边给出 $a$ 的办法只剩 $b-a=a$ 或 $K-\alpha=a$。前者给 $b=2a<2q$，于是 $K-\alpha>W$ 超过右边全部项。后者给 $\alpha=b=K-a>W$，与上段矛盾。故 $a\ge q$，由式 (1) 还得 $b-a\ge q$ 及 $b\ge2q$。

## 情形一，$a<2q$

若 $\alpha=a$，则 $K-a>W$，从而 $b=K-a$。此时 $h_j=1$，$\sum l_j=(z-a)_+$，其中正部记为 $x_+=\max\{x,0\}$。若 $a\le z$，式 (2) 给 $3a=4q+3t-2(z-a)$，即 $a=2q+t$，矛盾。若 $a>z$，有 $X_{t-1}-Y_{t-1}=z$，右侧却没有 $z$，因为 $Y_j\le z-1$ 且 $X_j\ge2q+1>z$。

若 $\alpha=b$，则 $b\le W$。设 $b=2q+s,\ J=\lfloor s/2\rfloor$，得

$$
 \sum h_j=2t-J,\qquad \sum l_j=(z-a)_++\varepsilon,\qquad
 \varepsilon=\mathbf1_{\{t=q,\ b=2q\}}.
$$

额外的 1 只在最高末端 $2q-1=b-1$ 时发生。式 (2) 化为 $s-J=-2(a-z)_+-2\varepsilon$。左非负右非正，故 $s=0,\varepsilon=0$。这样 $b=2q,t<q$ 且 $q\le a\le b-q$，只能 $a=q$。

## 情形二，$a\ge2q$

写 $a=2q+k,b=2q+s$。若 $b>W$，则 $b=K-a\le W$ 矛盾。因此

$$
 0\le k,\quad k+q\le s\le2t,\quad I=\lceil k/2\rceil,\quad J=\lfloor s/2\rfloor.
$$

此时 $l_j=0,\ h_j=\mathbf1_{j\ge I}+\mathbf1_{j\ge J}$，$I\le J\le t$，并由 $k\le2t-q,\ q\ge4$ 得 $I\le t-2$。若 $\alpha=b$，式 (2) 化为 $2q+2k+s=2t+I+J$，与 $t\le q,\ I\le k,\ J<s$ 矛盾。

若 $\alpha=a$，所有根至中点的差至少为 $2q$。式 (1) 右侧小于 $2q$ 的值恰为 $[q,z-1]$。旧内边差 $d_j=q+j+\mathbf1_{j\ge I}+\mathbf1_{j\ge J}$ 跳过 $q+I$，故只能由 $s-k=q+I$ 补入。若 $J\le t-2$，还会跳过 $q+J+1\le z-1$，没有第二条新内边能补。故 $J=t-\delta$，$\delta\in\{0,1\}$。消去所有低值后，剩余的内边差为 $e=d_{t-1}=z+\delta$。

令 $P=\{X_0,\ldots,X_{t-1},a\}$，$\rho(w)=K-w$。剩余等式为 $P\uplus\{b\}=\rho(P)\uplus\{e\}$。两侧分别并入其反射后消去公共项，得 $\{b,K-b\}=\{e,K-e\}$。由 $b\ge3q>2q+1\ge e$ 得 $b=K-e$，即 $s=q+t-\delta$。$\delta=0$ 时 $s\le2t$，$\delta=1$ 时 $J=t-1$ 给 $s\le2t-1$。两者均迫使 $t=q$。

此时 $s=2q-\delta,\ k+I=q-\delta=J$，式 (2) 又给 $3k=I+J=k+2I$。于是 $k=I=\lceil k/2\rceil$ 只能为 0 或 1，推出 $q=k+I+\delta\le3$，矛盾。

仅情形一留下的有序对可能成功。加回 1 即 $(2q+1,q+1)$。当 $t<q$ 时旧末端加 1，旧中点加 2，恰生成 $G_{t+1}$。约化中点集合在关于约化根值的一半的反射下不变，内边差等于对应末端约化值，故满足中心恒等式。证毕。
