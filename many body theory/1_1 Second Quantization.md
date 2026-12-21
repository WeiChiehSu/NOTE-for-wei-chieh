# Second Quantization: from identical particles to Fock space

這份筆記的主線是：從 first quantization 的多粒子波函數出發，透過全同粒子的交換對稱性建立 fermionic wave function，再利用 Slater determinant 推廣至 $N$ 粒子系統，最後引入 occupation number representation 與 Fock space。

The main idea of these notes is to start from many-particle wave functions in first quantization, construct fermionic wave functions through exchange symmetry, generalize them using Slater determinants, and finally introduce the occupation number representation and Fock space.

---

## 1. Why do we need second quantization?

在量子力學中，單粒子波函數可以寫成 $\Psi(\mathbf r,t)$，其中 $\mathbf r$ 是位置，$t$ 是時間。以下省略時間，採用 Hartree atomic units。

In quantum mechanics, a single-particle wave function is written as $\Psi(\mathbf r,t)$, where $\mathbf r$ is the position and $t$ is time. We omit the time dependence below and adopt Hartree atomic units.

$$
\hbar=m_e=e=4\pi\epsilon_0=1.
$$

對單電子系統，Schrödinger equation 為

For a single-electron system, the Schrödinger equation is

$$
\hat h\Psi(\mathbf r)=E\Psi(\mathbf r),\qquad
\hat h=-\frac12\nabla^2+V(\mathbf r).
$$

對兩個電子及 $N$ 個電子，波函數分別寫成

For two electrons and $N$ electrons, respectively, the wave functions are

$$
\Psi(\mathbf r_1,\mathbf r_2),\qquad
\Psi(\mathbf r_1,\ldots,\mathbf r_N).
$$

多電子 Hamiltonian 為

The many-electron Hamiltonian is

$$
\hat H=\sum_{i=1}^{N}\left[-\frac12\nabla_i^2+V(\mathbf r_i)\right]
+\frac12\sum_{i\ne j}\frac{1}{|\mathbf r_i-\mathbf r_j|}.
$$

第一項包含 kinetic energy 與 external potential；第二項是 Coulomb interaction。係數 $1/2$ 避免同一對電子被重複計算。

The first term contains the kinetic energy and external potential. The second term is the Coulomb interaction. The factor $1/2$ avoids double counting electron pairs.

First quantization 使用粒子座標描述多粒子系統，但有兩個需要處理的問題：全同粒子的交換對稱性，以及不同粒子數的量子態之間的連結（例如 particle creation and annihilation）。

First quantization describes many-particle systems using particle coordinates. Two issues motivate a different representation: exchange symmetry of identical particles and transitions between sectors with different particle numbers, such as particle creation and annihilation.

---

## 2. Identical particles（全同粒子）

考慮兩個 single-particle states $\phi_a(x)$ 與 $\phi_b(x)$，其中 $x=(\mathbf r,\sigma)$ 同時包含位置與 spin。

Consider two single-particle states $\phi_a(x)$ and $\phi_b(x)$, where $x=(\mathbf r,\sigma)$ includes both position and spin.

假設這些 states 滿足 orthonormality：

Assume that these states satisfy orthonormality:

$$
\langle\phi_a|\phi_b\rangle=\int dx\,\phi_a^*(x)\phi_b(x)=\delta_{ab},
$$

$$
\delta_{ab}=\begin{cases}1,&a=b,\\0,&a\ne b.\end{cases}
$$

這裡 $\int dx$ 代表空間積分與 spin 求和。

Here, $\int dx$ denotes spatial integration and summation over spin.

兩種可能的乘積波函數為

Two possible product wave functions are

$$
\Psi_A(x_1,x_2)=\phi_a(x_1)\phi_b(x_2),
$$

$$
\Psi_B(x_1,x_2)=\phi_b(x_1)\phi_a(x_2).
$$

對可區分粒子，兩種 assignment 可以代表不同物理情況；對全同粒子，粒子標籤本身沒有可觀測的物理意義。這不代表上述兩個乘積函數在數學上相等，而是必須建立具有正確交換對稱性的物理波函數。

For distinguishable particles, the two assignments can represent different physical situations. For identical particles, the particle labels themselves have no observable physical meaning. This does not mean that the two product functions are mathematically equal; instead, the physical wave function must have the appropriate exchange symmetry.

因此，我們希望將問題從「哪個電子位於哪個 state」轉換為「每個 state 有多少電子」。

We therefore want to replace the question of which electron occupies which state with the question of how many electrons occupy each state.

---

## 3. Exchange symmetry（交換對稱性）

### 3.1. Exchange operator

定義 exchange operator $\hat P_{12}$，其作用是交換兩個粒子的完整座標：

Define the exchange operator $\hat P_{12}$, which exchanges the complete coordinates of two particles:

$$
\hat P_{12}\Psi(x_1,x_2)=\Psi(x_2,x_1).
$$

連續交換兩次會回到原本的波函數。

Exchanging the particles twice restores the original wave function.

$$
\hat P_{12}^2\Psi(x_1,x_2)=\Psi(x_1,x_2).
$$

因此 / Therefore,

$$
\hat P_{12}^2=\hat I.
$$

### 3.2. Eigenvalues of the exchange operator

假設 $\Psi$ 是 exchange operator 的 eigenstate：

Assume that $\Psi$ is an eigenstate of the exchange operator:

$$
\hat P_{12}\Psi=\lambda\Psi.
$$

在等式兩側再次作用 $\hat P_{12}$，並利用算符的線性性：

Apply $\hat P_{12}$ again to both sides and use its linearity:

$$
\begin{aligned}
\hat P_{12}^2\Psi&=\hat P_{12}(\lambda\Psi)\\
&=\lambda\hat P_{12}\Psi\\
&=\lambda^2\Psi.
\end{aligned}
$$

由 $\hat P_{12}^2=\hat I$，對非零波函數得到

Using $\hat P_{12}^2=\hat I$, for a nonzero wave function we obtain

$$
\Psi=\lambda^2\Psi\quad\Rightarrow\quad\lambda^2=1\quad\Rightarrow\quad\lambda=\pm1.
$$

在通常的 boson / fermion 統計中：

For ordinary bosonic and fermionic statistics:

- Boson（玻色子）：$\lambda=+1$，symmetric wave function.
- Fermion（費米子）：$\lambda=-1$，antisymmetric wave function.

$$
\Psi_B(x_2,x_1)=+\Psi_B(x_1,x_2),
$$

$$
\Psi_F(x_2,x_1)=-\Psi_F(x_1,x_2).
$$

交換算符的代數性質給出可能的本徵值；電子屬於 fermion 則是物理上的統計性質。

The algebra of the exchange operator determines its possible eigenvalues; the fact that electrons are fermions is a physical statistical property.

---

## 4. Construct an antisymmetric wave function

### 4.1. Linear superposition

對兩個不同且正交歸一的 single-electron states，建立下列 linear superposition：

For two distinct orthonormal single-electron states, construct the following linear superposition:

$$
\Psi_F(x_1,x_2)=C[\phi_a(x_1)\phi_b(x_2)-\phi_b(x_1)\phi_a(x_2)].
$$

其中 $C$ 是 normalization coefficient。

Here, $C$ is the normalization coefficient.

### 4.2. Check antisymmetry

交換 $x_1$ 與 $x_2$：

Exchange $x_1$ and $x_2$:

$$
\begin{aligned}
\Psi_F(x_2,x_1)&=C[\phi_a(x_2)\phi_b(x_1)-\phi_b(x_2)\phi_a(x_1)]\\
&=-C[\phi_a(x_1)\phi_b(x_2)-\phi_b(x_1)\phi_a(x_2)]\\
&=-\Psi_F(x_1,x_2).
\end{aligned}
$$

這裡使用的是普通複數函數乘法的交換性，而不是 fermionic operators 的交換關係。

Here we use the commutativity of ordinary complex-valued functions, not the exchange relations of fermionic operators.

### 4.3. Determine the normalization coefficient

總機率必須等於 1。

The total probability must equal one.

$$
\langle\Psi_F|\Psi_F\rangle=\int dx_1dx_2\,|\Psi_F(x_1,x_2)|^2=1.
$$

令 / Let

$$
A=\phi_a(x_1)\phi_b(x_2),\qquad B=\phi_b(x_1)\phi_a(x_2).
$$

因此 / Therefore,

$$
1=|C|^2\int dx_1dx_2\,(A^*A-A^*B-B^*A+B^*B).
$$

逐項計算，使用 single-particle orthonormality：

Evaluate each term using single-particle orthonormality:

$$
\int dx_1dx_2\,A^*A=\int dx_1|\phi_a(x_1)|^2\int dx_2|\phi_b(x_2)|^2=1.
$$

$$
\int dx_1dx_2\,B^*B=\int dx_1|\phi_b(x_1)|^2\int dx_2|\phi_a(x_2)|^2=1.
$$

$$
\begin{aligned}
\int dx_1dx_2\,A^*B&=\langle\phi_a|\phi_b\rangle\langle\phi_b|\phi_a\rangle\\
&=0.
\end{aligned}
$$

同理 / Similarly,

$$
\int dx_1dx_2\,B^*A=0.
$$

所以 / Thus,

$$
1=|C|^2(1-0-0+1)=2|C|^2.
$$

選擇整體相位使 $C$ 為正實數：

Choose the overall phase so that $C$ is real and positive:

$$
C=\frac1{\sqrt2}.
$$

最終得到同時滿足 antisymmetry 與 normalization 的波函數：

The resulting wave function satisfies both antisymmetry and normalization:

$$
\boxed{\Psi_F(x_1,x_2)=\frac1{\sqrt2}[\phi_a(x_1)\phi_b(x_2)-\phi_b(x_1)\phi_a(x_2)]}.
$$

---

## 5. Pauli exclusion principle（包利不相容原理）

如果兩個電子佔據同一個完整 single-particle state，即 $a=b$，則 antisymmetrized product 為

If two electrons occupy the same complete single-particle state, i.e. $a=b$, the antisymmetrized product becomes

$$
\phi_a(x_1)\phi_a(x_2)-\phi_a(x_1)\phi_a(x_2)=0.
$$

零波函數無法歸一化，因此不代表有效的物理量子態。

The zero wave function cannot be normalized and therefore does not represent a valid physical quantum state.

這就是 Pauli exclusion principle 在 antisymmetric wave function 中的數學表現。例如 $|1,1,0\rangle$ 是允許的 fermionic occupation state，但 $|2,0,0\rangle$ 不允許。

This is the mathematical manifestation of the Pauli exclusion principle in an antisymmetric wave function. For example, $|1,1,0\rangle$ is allowed, whereas $|2,0,0\rangle$ is forbidden for fermions.

注意：這裡的 state 包含 spin；相同 spatial orbital 仍可容納兩個不同 spin states 的電子。

Note that the state includes spin; two electrons with different spin states may occupy the same spatial orbital.

---

## 6. Slater determinant（斯萊特行列式）

### 6.1. Two-electron system

二階行列式的定義為

The definition of a second-order determinant is

$$
\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc.
$$

因此兩電子 antisymmetric wave function 可以寫成

Therefore, the two-electron antisymmetric wave function can be written as

$$
\Psi_F(x_1,x_2)=\frac1{\sqrt{2!}}
\begin{vmatrix}
\phi_a(x_1)&\phi_b(x_1)\\
\phi_a(x_2)&\phi_b(x_2)
\end{vmatrix}.
$$

這就是 Slater determinant。

This is the Slater determinant.

### 6.2. Why does exchanging particles change the sign?

交換行列式的兩個 rows：

Exchange two rows of the determinant:

$$
\begin{vmatrix}c&d\\a&b\end{vmatrix}=cb-ad=-(ad-bc)=-\begin{vmatrix}a&b\\c&d\end{vmatrix}.
$$

每個 row 對應一個粒子座標，因此交換粒子等同於交換兩個 rows，行列式自然變號。

Each row corresponds to a particle coordinate. Exchanging particles is therefore equivalent to exchanging two rows, which changes the sign of the determinant.

### 6.3. Generalization to an N-electron system

對 $N$ 個不同且正交歸一的 single-particle orbitals：

For $N$ distinct orthonormal single-particle orbitals:

$$
\Psi_F(x_1,\ldots,x_N)=\frac1{\sqrt{N!}}
\begin{vmatrix}
\phi_1(x_1)&\cdots&\phi_N(x_1)\\
\phi_1(x_2)&\cdots&\phi_N(x_2)\\
\vdots&\ddots&\vdots\\
\phi_1(x_N)&\cdots&\phi_N(x_N)
\end{vmatrix}.
$$

行列式展開有 $N!$ 個排列項。由於 orbitals 正交歸一，不同排列的乘積態之間的 overlap 為零，而每個排列項的 norm 為 1。

The determinant expands into $N!$ permutation terms. Because the orbitals are orthonormal, overlaps between distinct permutation product states vanish, while each term has unit norm.

$$
\langle\Psi_F|\Psi_F\rangle=|C|^2N!=1\quad\Rightarrow\quad C=\frac1{\sqrt{N!}}.
$$

補充：若兩個 columns 相同，行列式為零，這也直接反映 Pauli exclusion principle。單一 Slater determinant 不一定足以描述真實 interacting many-body system；一般可使用多個 determinants 的 linear combination。

Additional clarification: identical columns make the determinant vanish, directly reflecting the Pauli exclusion principle. A single Slater determinant is not generally sufficient to describe an interacting many-body system; a linear combination of determinants may be needed.

---

## 7. Occupation number representation（佔據數表象）

假設系統有四個 orthonormal single-particle states：

Suppose the system has four orthonormal single-particle states:

$$
\phi_1,\quad\phi_2,\quad\phi_3,\quad\phi_4.
$$

兩個電子佔據 state 1 與 state 3。

Two electrons occupy states 1 and 3.

### First quantization

$$
\Psi_F(x_1,x_2)=\frac1{\sqrt2}
\begin{vmatrix}\phi_1(x_1)&\phi_3(x_1)\\\phi_1(x_2)&\phi_3(x_2)\end{vmatrix}.
$$

### Second quantization

定義 $n_i$ 為第 $i$ 個 single-particle state 的 occupation number。

Define $n_i$ as the occupation number of the $i$-th single-particle state.

$$
n_1=1,\quad n_2=0,\quad n_3=1,\quad n_4=0.
$$

因此同一個多粒子態可以用 occupation number ket 表示（採用固定的 orbital ordering）：

The same many-particle state can therefore be represented by an occupation number ket, using a fixed orbital ordering:

$$
\boxed{|n_1,n_2,n_3,n_4\rangle=|1,0,1,0\rangle}.
$$

---

## 8. Occupation numbers of electrons and phonons

由於 Pauli exclusion principle，fermion 的每個 state 最多只能佔據一個粒子。Boson 則沒有這個限制。

Due to the Pauli exclusion principle, each fermionic state can contain at most one particle. Bosons do not have this restriction.

| Particle | Occupation number | Example |
| --- | --- | --- |
| Fermion (electron) | $n_i\in\{0,1\}$ | $\lvert1,0,1,1,0\rangle$ |
| Boson (phonon) | $n_i\in\{0,1,2,\ldots\}$ | $\lvert2,0,3,1,0\rangle$ |

總粒子數（對 phonon 而言是總激發數）為

The total particle number (total excitation number for phonons) is

$$
N=\sum_i n_i.
$$

---

## 9. Fock space（福克空間）

### 9.1. Fixed-particle-number Hilbert spaces

兩粒子波函數 $\Psi(x_1,x_2)$ 與三粒子波函數 $\Psi(x_1,x_2,x_3)$ 分別屬於不同的 Hilbert spaces。

Two-particle and three-particle wave functions belong to different Hilbert spaces.

定義 $\mathcal H_N$ 為具有 $N$ 個粒子的 Hilbert space，並具有適當的 bosonic 或 fermionic exchange symmetry。

Define $\mathcal H_N$ as the Hilbert space of $N$ particles with the appropriate bosonic or fermionic exchange symmetry.

### 9.2. Direct sum（直和）

Fock space 是所有固定粒子數 Hilbert spaces 的 Hilbert direct sum：

Fock space is the Hilbert direct sum of all fixed-particle-number Hilbert spaces:

$$
\boxed{\mathcal F=\bigoplus_{N=0}^{\infty}\mathcal H_N=\mathcal H_0\oplus\mathcal H_1\oplus\mathcal H_2\oplus\cdots}.
$$

直和的簡單例子：若 $V_1=\{(x,0)\}$，$V_2=\{(0,y)\}$，則

A simple example of a direct sum: if $V_1=\{(x,0)\}$ and $V_2=\{(0,y)\}$, then

$$
V_1\oplus V_2=\{(x,0)+(0,y)=(x,y)\}.
$$

同樣地，Fock-space vector 可以用各粒子數 sector 的分量表示：

Similarly, a Fock-space vector can be represented by components in different particle-number sectors:

$$
|\Psi\rangle=\begin{pmatrix}|\psi_0\rangle\\|\psi_1\rangle\\|\psi_2\rangle\\\vdots\end{pmatrix},\qquad |\psi_N\rangle\in\mathcal H_N.
$$

不同粒子數 sectors 彼此正交；這個數學空間讓我們可以統一描述改變粒子數的操作。

Different particle-number sectors are mutually orthogonal. This mathematical space provides a unified description of operations that change particle number.

### 9.3. Example: three fermionic single-particle states

對三個 fermionic single-particle states，每個 state 只能是 0 或 1，因此各 sector 的 basis 為

For three fermionic single-particle states, each occupation number is either zero or one. The basis of each sector is

| Sector | Basis states | Dimension |
| --- | --- | ---: |
| $\mathcal H_3$ | $\lvert1,1,1\rangle$ | 1 |
| $\mathcal H_2$ | $\lvert1,1,0\rangle$, $\lvert1,0,1\rangle$, $\lvert0,1,1\rangle$ | 3 |
| $\mathcal H_1$ | $\lvert1,0,0\rangle$, $\lvert0,1,0\rangle$, $\lvert0,0,1\rangle$ | 3 |
| $\mathcal H_0$ | $\lvert0,0,0\rangle$ (vacuum state) | 1 |

因此 Fock space 的總維度為

Therefore, the total dimension of Fock space is

$$
\dim\mathcal F=1+3+3+1=8.
$$

---

## 10. Exercise: four single-particle states

給定四個 orthonormal states $\phi_1,\phi_2,\phi_3,\phi_4$，兩個電子佔據 $\phi_2$ 與 $\phi_4$。

Given four orthonormal states $\phi_1,\phi_2,\phi_3,\phi_4$, two electrons occupy $\phi_2$ and $\phi_4$.

### 10.1. Construct and normalize the wave function

$$
\Psi_F(x_1,x_2)=C[\phi_2(x_1)\phi_4(x_2)-\phi_4(x_1)\phi_2(x_2)].
$$

令 / Let

$$
A=\phi_2(x_1)\phi_4(x_2),\qquad B=\phi_4(x_1)\phi_2(x_2).
$$

利用正交歸一條件 / Using orthonormality:

$$
\begin{aligned}
\langle\Psi_F|\Psi_F\rangle=|C|^2[&\langle2|2\rangle\langle4|4\rangle-\langle2|4\rangle\langle4|2\rangle\\
&-\langle4|2\rangle\langle2|4\rangle+\langle4|4\rangle\langle2|2\rangle]\\
&=2|C|^2=1.
\end{aligned}
$$

$$
\boxed{\Psi_F(x_1,x_2)=\frac1{\sqrt2}[\phi_2(x_1)\phi_4(x_2)-\phi_4(x_1)\phi_2(x_2)]}.
$$

### 10.2. Check exchange antisymmetry

$$
\begin{aligned}
\Psi_F(x_2,x_1)&=\frac1{\sqrt2}[\phi_2(x_2)\phi_4(x_1)-\phi_4(x_2)\phi_2(x_1)]\\
&=-\frac1{\sqrt2}[\phi_2(x_1)\phi_4(x_2)-\phi_4(x_1)\phi_2(x_2)]\\
&=-\Psi_F(x_1,x_2).
\end{aligned}
$$

### 10.3. Occupation number representation

$$
\boxed{|0,1,0,1\rangle}.
$$

### 10.4. Construct the complete fermionic Fock-space basis

| Sector | Basis states | Dimension |
| --- | --- | ---: |
| $\mathcal H_4$ | $\lvert1,1,1,1\rangle$ | 1 |
| $\mathcal H_3$ | $\lvert1,1,1,0\rangle$, $\lvert1,1,0,1\rangle$, $\lvert1,0,1,1\rangle$, $\lvert0,1,1,1\rangle$ | 4 |
| $\mathcal H_2$ | $\lvert1,1,0,0\rangle$, $\lvert1,0,1,0\rangle$, $\lvert1,0,0,1\rangle$, $\lvert0,1,1,0\rangle$, $\lvert0,1,0,1\rangle$, $\lvert0,0,1,1\rangle$ | 6 |
| $\mathcal H_1$ | $\lvert1,0,0,0\rangle$, $\lvert0,1,0,0\rangle$, $\lvert0,0,1,0\rangle$, $\lvert0,0,0,1\rangle$ | 4 |
| $\mathcal H_0$ | $\lvert0,0,0,0\rangle$ | 1 |

$$
\boxed{\dim\mathcal F=1+4+6+4+1=16}.
$$

補充：對 $M$ 個 fermionic single-particle states，固定 $N$ 粒子時有 $\binom{M}{N}$ 種選擇，因此

Additional clarification: for $M$ fermionic single-particle states, there are $\binom{M}{N}$ choices at fixed particle number $N$. Therefore,

$$
\dim\mathcal F=\sum_{N=0}^{M}\binom{M}{N}=2^M.
$$

---

## 11. Summary

這份筆記建立了從 particle-coordinate representation 到 occupation number representation 的轉換。Exchange symmetry 決定 fermionic wave function 必須反對稱；Slater determinant 自動滿足此條件，而 Fock space 將不同粒子數的 Hilbert spaces 統一在同一個空間中。

These notes establish the transition from the particle-coordinate representation to the occupation number representation. Fermionic wave functions must be antisymmetric under exchange; Slater determinants automatically satisfy this condition, while Fock space unifies Hilbert spaces with different particle numbers.

下一步是定義作用在 occupation number states 上的 creation and annihilation operators。本篇尚未推導這些算符。

The next step is to define creation and annihilation operators acting on occupation number states. Their derivation is not included in these notes.
