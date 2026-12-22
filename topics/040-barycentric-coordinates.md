# 무게중심 좌표

삼각형의 세 꼭짓점 $\mathrm{A}$, $\mathrm{B}$, $\mathrm{C}$ 에 무게 $\alpha$, $\beta$, $\gamma$ 인 추를 매달았을 때, 삼각형이 수평으로 균형을 이루는 받침점 $\mathrm{P}$ 를 이 글에서는 **가중중심**이라고 부르겠습니다. 가중중심은 다음 벡터 식으로 정의합니다.

$$\alpha\overrightarrow{\mathrm{PA}} + \beta\overrightarrow{\mathrm{PB}} + \gamma\overrightarrow{\mathrm{PC}} = \vec{0}$$

이 글에서는 세 가지를 보이겠습니다. 첫째, 이 식을 만족하는 점은 **$\mathrm{P} = \dfrac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}$ 하나뿐**입니다. 둘째, 가중중심이 삼각형을 나눈 세 삼각형의 넓이 비는 **$\triangle\mathrm{PBC} : \triangle\mathrm{PCA} : \triangle\mathrm{PAB} = \alpha : \beta : \gamma$** 입니다(이 글에서는 이것을 **가중심 정리**라고 부릅니다). 셋째, 거꾸로 삼각형 안의 어떤 점이든 이런 무게 세 개로 나타낼 수 있어서, 무게의 비 $(\alpha : \beta : \gamma)$ 를 그 점의 좌표로 쓸 수 있습니다. 이것이 **무게중심 좌표**(바리센트릭 좌표, barycentric coordinates)입니다.

마지막으로 이 생각을 쓰면 짧게 풀리는 2019학년도 수능 가형 19번을 풀겠습니다.

## 1. 두 점의 지렛대

세 점으로 가기 전에, 목표는 **두 점에 매단 무게가 균형을 이루는 점의 위치**를 구하는 것입니다.

막대의 양 끝 $\mathrm{A}$, $\mathrm{B}$ 에 무게 $\alpha$, $\beta$ 인 추를 매달고 점 $\mathrm{P}$ 에서 받친다고 하겠습니다. 아르키메데스의 지렛대 원리에 따르면 막대가 수평을 이루는 조건은 **(무게) × (받침점까지의 거리)** 가 양쪽에서 같은 것입니다.

$$\alpha \times \overline{\mathrm{PA}} = \beta \times \overline{\mathrm{PB}}$$

그래서 $\overline{\mathrm{PA}} : \overline{\mathrm{PB}} = \beta : \alpha$ 입니다. 받침점은 선분 $\mathrm{AB}$ 를 **무게의 거꾸로 비**로 내분하는 점이고, 무거운 쪽에 더 가깝습니다. 내분점 공식으로 쓰면

$$\mathrm{P} = \frac{\alpha\mathrm{A} + \beta\mathrm{B}}{\alpha + \beta}$$

입니다. 여기서 $\mathrm{A}$, $\mathrm{B}$, $\mathrm{P}$ 는 각 점의 위치벡터(원점에서 그 점까지의 벡터)를 뜻합니다. 이 식은 **무게를 가중치로 한 위치의 평균**, 즉 가중평균입니다.

![그림 1](040-barycentric-coordinates/fig-001.png)

파란 추(무게 $2$)를 $\mathrm{A}$ 에, 주황 추(무게 $1$)를 $\mathrm{B}$ 에 매단 막대입니다. 빨간 받침점 $\mathrm{P}$ 는 무거운 파란 추 쪽으로 다가가서 $\overline{\mathrm{PA}} = 1$, $\overline{\mathrm{PB}} = 2$ 인 곳에 있고, 이때 양쪽의 (무게) × (거리) 가 $2 \times 1 = 1 \times 2$ 로 같습니다.

두 점의 경우도 벡터로 쓰면 $\alpha\overrightarrow{\mathrm{PA}} + \beta\overrightarrow{\mathrm{PB}} = \vec{0}$ 입니다. $\overrightarrow{\mathrm{PA}}$ 와 $\overrightarrow{\mathrm{PB}}$ 는 방향이 반대이고 길이의 비가 $\beta : \alpha$ 이므로, 무게를 곱하면 크기가 같아져서 서로 지워집니다.

## 2. 가중중심 — 세 점의 평형

이 절의 목표는 정의 식 $\alpha\overrightarrow{\mathrm{PA}} + \beta\overrightarrow{\mathrm{PB}} + \gamma\overrightarrow{\mathrm{PC}} = \vec{0}$ 을 만족하는 점이

$$\mathrm{P} = \frac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}$$

임을 보이는 것입니다. 이 절에서 무게 $\alpha$, $\beta$, $\gamma$ 는 모두 양수이고, 따라서 $\alpha + \beta + \gamma \ne 0$ 입니다.

### 위치벡터로 유도하기

벡터 $\overrightarrow{\mathrm{PA}}$ 는 "끝점의 위치벡터 빼기 시작점의 위치벡터" 이므로 $\overrightarrow{\mathrm{PA}} = \mathrm{A} - \mathrm{P}$ 입니다. 정의 식의 세 벡터를 모두 이렇게 바꾸면

$$\alpha(\mathrm{A} - \mathrm{P}) + \beta(\mathrm{B} - \mathrm{P}) + \gamma(\mathrm{C} - \mathrm{P}) = \vec{0}$$

이고, $\mathrm{P}$ 가 들어간 항을 한쪽으로 모으면

$$(\alpha + \beta + \gamma)\,\mathrm{P} = \alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}$$

입니다. 양변을 $\alpha + \beta + \gamma$ 로 나누면 원하는 식이 나옵니다. 거꾸로 이 $\mathrm{P}$ 를 넣으면 정의 식이 성립하므로, 두 식은 같은 말입니다.

$$\alpha\overrightarrow{\mathrm{PA}} + \beta\overrightarrow{\mathrm{PB}} + \gamma\overrightarrow{\mathrm{PC}} = \vec{0} \iff \mathrm{P} = \frac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}$$

무게가 모두 같으면($\alpha = \beta = \gamma$) $\mathrm{P} = \dfrac{\mathrm{A} + \mathrm{B} + \mathrm{C}}{3}$ 이 되어, 교과서에 나오는 보통의 **무게중심**입니다. 가중중심은 무게중심에서 세 꼭짓점의 무게를 서로 다르게 바꾼 것입니다.

<aside>

💡 위의 계산에서 시작점 $\mathrm{P}$ 를 어디로 잡든 상관이 없다는 점이 중요합니다. 위치벡터의 원점을 어디에 두어도 결과 식의 모양은 같습니다. 그래서 문제를 풀 때는 계산이 가장 쉬운 곳에 원점을 잡으면 됩니다(5절).

</aside>

### 지렛대를 두 번 쓰기

같은 결과를 1절의 지렛대로도 얻을 수 있습니다. 목표는 **세 무게를 두 번의 지렛대로 한 점에 모으는 것**입니다.

먼저 $\mathrm{B}$, $\mathrm{C}$ 의 두 추만 보면, 이 둘은 지렛대 원리에 따라 선분 $\mathrm{BC}$ 위의 점

$$\mathrm{E} = \frac{\beta\mathrm{B} + \gamma\mathrm{C}}{\beta + \gamma}, \qquad \overline{\mathrm{BE}} : \overline{\mathrm{EC}} = \gamma : \beta$$

에서 균형을 이룹니다. 균형을 이룬 두 추는 받침점 $\mathrm{E}$ 에 무게 $\beta + \gamma$ 인 추 하나를 매단 것과 같은 효과를 냅니다. 이제 $\mathrm{A}$ 의 무게 $\alpha$ 와 $\mathrm{E}$ 의 무게 $\beta + \gamma$ 를 다시 지렛대로 모으면

$$\mathrm{P} = \frac{\alpha\mathrm{A} + (\beta + \gamma)\mathrm{E}}{\alpha + \beta + \gamma} = \frac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}, \qquad \overline{\mathrm{AP}} : \overline{\mathrm{PE}} = (\beta + \gamma) : \alpha$$

가 됩니다. $(\beta + \gamma)\mathrm{E} = \beta\mathrm{B} + \gamma\mathrm{C}$ 이므로 두 번째 등호가 성립합니다.

![그림 2](040-barycentric-coordinates/fig-002.png)

$\alpha = 2$, $\beta = 1$, $\gamma = 3$ 인 예입니다. 1단계에서 주황 추(무게 $1$)와 초록 추(무게 $3$)를 $\overline{\mathrm{BE}} : \overline{\mathrm{EC}} = 3 : 1$ 인 점 $\mathrm{E}$ 에 모아 보라 추(무게 $4$)로 바꿉니다. 2단계에서 파란 추(무게 $2$)와 보라 추(무게 $4$)를 보라 점선 위에서 $\overline{\mathrm{AP}} : \overline{\mathrm{PE}} = 4 : 2$ 인 빨간 점 $\mathrm{P}$ 에 모읍니다. 이 $\mathrm{P}$ 가 $\dfrac{2\mathrm{A} + \mathrm{B} + 3\mathrm{C}}{6}$ 입니다.

어느 두 추를 먼저 모아도 결과가 같습니다. 식 $\dfrac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}$ 가 세 점에 대해 대칭이기 때문입니다.

## 3. 가중심 정리 — 넓이 비가 곧 무게

이 절의 목표는 가중중심 $\mathrm{P}$ 가 삼각형 $\mathrm{ABC}$ 를 나눈 세 삼각형의 넓이 비가

$$\triangle\mathrm{PBC} : \triangle\mathrm{PCA} : \triangle\mathrm{PAB} = \alpha : \beta : \gamma$$

라는 것을 보이는 것입니다. 꼭짓점 $\mathrm{A}$ 의 무게 $\alpha$ 는 $\mathrm{A}$ 와 **마주 보는** 삼각형 $\mathrm{PBC}$ 의 넓이에 대응합니다.

### 증명 — 같은 밑변, 높이의 비

$\triangle\mathrm{PBC}$ 와 $\triangle\mathrm{ABC}$ 는 밑변 $\mathrm{BC}$ 가 같습니다. 밑변이 같은 두 삼각형의 넓이 비는 높이의 비이므로, 두 꼭짓점 $\mathrm{P}$, $\mathrm{A}$ 에서 직선 $\mathrm{BC}$ 까지의 높이를 $h_{\mathrm{P}}$, $h_{\mathrm{A}}$ 라 하면

$$\frac{\triangle\mathrm{PBC}}{\triangle\mathrm{ABC}} = \frac{h_{\mathrm{P}}}{h_{\mathrm{A}}}$$

입니다. 그런데 2절에서 본 것처럼 $\mathrm{P}$ 는 $\mathrm{A}$ 와 $\mathrm{BC}$ 위의 점 $\mathrm{E}$ 를 잇는 선분 위에 있습니다. 점 $\mathrm{E}$ 는 직선 $\mathrm{BC}$ 위에 있어서 높이가 $0$ 이고, 선분 $\mathrm{EA}$ 를 따라 $\mathrm{E}$ 에서 $\mathrm{A}$ 쪽으로 갈수록 높이는 거리에 비례해서 커집니다(닮은 직각삼각형). 그래서 높이의 비는 선분 길이의 비와 같습니다.

$$\frac{h_{\mathrm{P}}}{h_{\mathrm{A}}} = \frac{\overline{\mathrm{PE}}}{\overline{\mathrm{AE}}} = \frac{\alpha}{(\beta + \gamma) + \alpha}$$

마지막 등호는 2절의 $\overline{\mathrm{AP}} : \overline{\mathrm{PE}} = (\beta + \gamma) : \alpha$ 에서 왔습니다. 따라서

$$\triangle\mathrm{PBC} = \frac{\alpha}{\alpha + \beta + \gamma}\,\triangle\mathrm{ABC}$$

입니다.

![그림 3](040-barycentric-coordinates/fig-003.png)

그림 2와 같은 삼각형입니다. 파랗게 칠한 $\triangle\mathrm{PBC}$ 와 큰 삼각형 $\triangle\mathrm{ABC}$ 는 밑변 $\mathrm{BC}$ 를 함께 씁니다. 회색 점선 $h_{\mathrm{A}}$ 와 파란 점선 $h_{\mathrm{P}}$ 가 두 높이이고, 그 비는 보라 점선 위의 길이 비 $\overline{\mathrm{PE}} : \overline{\mathrm{AE}} = 2 : 6$ 과 같습니다. 그래서 파란 삼각형의 넓이는 전체의 $\dfrac{2}{6}$ 입니다.

같은 논리를 꼭짓점 $\mathrm{B}$, $\mathrm{C}$ 에 대해 되풀이하면(이번에는 $\mathrm{C}$, $\mathrm{A}$ 의 추를 먼저 모으거나 $\mathrm{A}$, $\mathrm{B}$ 의 추를 먼저 모으면 됩니다)

$$\triangle\mathrm{PCA} = \frac{\beta}{\alpha + \beta + \gamma}\,\triangle\mathrm{ABC}, \qquad \triangle\mathrm{PAB} = \frac{\gamma}{\alpha + \beta + \gamma}\,\triangle\mathrm{ABC}$$

이므로 세 넓이의 비는 $\alpha : \beta : \gamma$ 입니다.

![그림 4](040-barycentric-coordinates/fig-004.png)

$2\overrightarrow{\mathrm{PA}} + \overrightarrow{\mathrm{PB}} + 3\overrightarrow{\mathrm{PC}} = \vec{0}$ 인 점 $\mathrm{P}$ 와 세 삼각형입니다. 파란 추(무게 $2$)가 달린 $\mathrm{A}$ 의 맞은편 파란 삼각형 $\mathrm{PBC}$, 주황 추(무게 $1$)가 달린 $\mathrm{B}$ 의 맞은편 주황 삼각형 $\mathrm{PCA}$, 초록 추(무게 $3$)가 달린 $\mathrm{C}$ 의 맞은편 초록 삼각형 $\mathrm{PAB}$ 의 넓이가 $2 : 1 : 3$ 입니다. 가장 무거운 $\mathrm{C}$ 쪽으로 $\mathrm{P}$ 가 끌려가서, $\mathrm{C}$ 와 마주 보는 초록 삼각형이 가장 커집니다.

<aside>

⚠️ 꼭짓점의 무게는 **그 꼭짓점이 들어 있지 않은** 삼각형, 즉 마주 보는 삼각형의 넓이에 대응합니다. $\alpha$ 를 $\triangle\mathrm{PAB}$ 처럼 $\mathrm{A}$ 가 들어 있는 삼각형에 맞추면 틀립니다. "무거운 꼭짓점일수록 $\mathrm{P}$ 를 끌어당겨서, 맞은편 삼각형이 커진다" 고 기억하면 헷갈리지 않습니다.

</aside>

## 4. 무게중심 좌표

지금까지는 무게를 먼저 주고 점을 찾았습니다. 이 절의 목표는 거꾸로 **삼각형 안의 어떤 점이든 세 무게로 나타낼 수 있다**는 것을 보이는 것입니다.

삼각형 $\mathrm{ABC}$ 안의 점 $\mathrm{X}$ 를 아무것이나 잡고, 세 넓이를 무게로 삼아

$$\alpha = \triangle\mathrm{XBC}, \quad \beta = \triangle\mathrm{XCA}, \quad \gamma = \triangle\mathrm{XAB}$$

라고 하겠습니다. 이 무게로 만든 가중중심 $\mathrm{P} = \dfrac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}$ 는 3절에 따라 $\triangle\mathrm{PBC} = \triangle\mathrm{XBC}$, $\triangle\mathrm{PCA} = \triangle\mathrm{XCA}$ 입니다. 넓이가 같으면 밑변 $\mathrm{BC}$ 까지의 높이가 같으므로 $\mathrm{P}$ 와 $\mathrm{X}$ 는 $\mathrm{BC}$ 에 평행한 같은 직선 위에 있고, 마찬가지로 $\mathrm{CA}$ 에 평행한 같은 직선 위에도 있습니다. 평행하지 않은 두 직선은 한 점에서만 만나므로 $\mathrm{P} = \mathrm{X}$ 입니다.

그래서 삼각형 안의 모든 점 $\mathrm{X}$ 는

$$\mathrm{X} = \frac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}, \qquad \alpha : \beta : \gamma = \triangle\mathrm{XBC} : \triangle\mathrm{XCA} : \triangle\mathrm{XAB}$$

로 쓸 수 있습니다. 이 비 $(\alpha : \beta : \gamma)$ 를 점 $\mathrm{X}$ 의 **무게중심 좌표**(바리센트릭 좌표)라고 합니다. **넓이 비가 곧 좌표**입니다.

- 좌표는 **비**라서, 세 수에 같은 수를 곱해도 같은 점입니다. $(2 : 1 : 3)$ 과 $(4 : 2 : 6)$ 은 같은 점이고, 합이 $1$ 이 되도록 $\left(\frac{2}{6} : \frac{1}{6} : \frac{3}{6}\right)$ 로 맞춰 쓰기도 합니다. 이렇게 맞춘 값은 각 삼각형이 전체에서 차지하는 넓이의 비율입니다.
- 꼭짓점 $\mathrm{A}$ 는 $(1 : 0 : 0)$, 변 $\mathrm{BC}$ 위의 점은 $(0 : \beta : \gamma)$ 처럼 첫 좌표가 $0$ 이고, 무게중심은 $(1 : 1 : 1)$ 입니다.
- 무게가 음수인 것까지 허용하면 삼각형 밖의 점도 나타낼 수 있습니다. 이때는 넓이에 부호를 붙여서(점이 변의 바깥쪽에 있으면 음수) 생각합니다. 고교 문제에서는 거의 삼각형 안의 점만 나옵니다.

<aside>

💡 보통의 $xy$ 좌표는 축 두 개를 따로 정해야 하지만, 무게중심 좌표는 **삼각형 하나만 있으면** 정해집니다. 그래서 삼각형 안의 점이 주어지고 넓이 비나 벡터 식을 묻는 문제에서는, 좌표축 없이도 점의 위치를 바로 쓸 수 있습니다.

</aside>

한 가지 성질을 더 보겠습니다. 위치벡터의 가중평균에 대해서는, 어떤 직선까지의 **부호 있는 거리**(직선의 한쪽은 양수, 반대쪽은 음수)도 똑같이 가중평균이 됩니다. 직선 $\ell$ 까지의 부호 있는 거리를 $d(\cdot)$ 라 하면

$$d(\mathrm{X}) = \frac{\alpha\,d(\mathrm{A}) + \beta\,d(\mathrm{B}) + \gamma\,d(\mathrm{C})}{\alpha + \beta + \gamma}$$

입니다. 직선 $\ell$ 을 $y$ 축으로 잡으면 부호 있는 거리가 곧 $x$ 좌표이고, 위치벡터의 가중평균은 $x$ 좌표끼리의 가중평균이기 때문입니다. 이 성질은 다음 절에서 바로 씁니다.

## 5. 2019학년도 수능 가형 19번

> 한 변의 길이가 $12$ 인 정삼각형 $\mathrm{BCD}$ 를 한 면으로 하는 사면체 $\mathrm{ABCD}$ 의 꼭짓점 $\mathrm{A}$ 에서 평면 $\mathrm{BCD}$ 에 내린 수선의 발을 $\mathrm{H}$ 라 할 때, 점 $\mathrm{H}$ 는 삼각형 $\mathrm{BCD}$ 의 내부에 놓여 있다. 삼각형 $\mathrm{CDH}$ 의 넓이는 삼각형 $\mathrm{BCH}$ 의 넓이의 $3$ 배, 삼각형 $\mathrm{DBH}$ 의 넓이는 삼각형 $\mathrm{BCH}$ 의 넓이의 $2$ 배이고 $\overline{\mathrm{AH}}=3$ 이다. 선분 $\mathrm{BD}$ 의 중점을 $\mathrm{M}$, 점 $\mathrm{A}$ 에서 선분 $\mathrm{CM}$ 에 내린 수선의 발을 $\mathrm{Q}$ 라 할 때, 선분 $\mathrm{AQ}$ 의 길이는? [$4$점]
>
> ① $\sqrt{11}$ ② $2\sqrt{3}$ ③ $\sqrt{13}$ ④ $\sqrt{14}$ ⑤ $\sqrt{15}$

![그림 5](040-barycentric-coordinates/fig-005.png)

사면체를 비스듬히 본 그림입니다. 회색으로 칠한 면이 정삼각형 $\mathrm{BCD}$ 이고, 파란 선분 $\mathrm{AH}$ 가 평면 $\mathrm{BCD}$ 에 내린 수선(길이 $3$), 보라 선분이 $\mathrm{C}$ 와 $\mathrm{BD}$ 의 중점 $\mathrm{M}$ 을 잇는 선분 $\mathrm{CM}$ 입니다. 초록 선분 $\mathrm{HQ}$ 와 빨간 선분 $\mathrm{AQ}$ 가 모두 보라 선분 $\mathrm{CM}$ 과 수직으로 만나고, 빨간 선분의 길이가 구하는 값입니다.

### 1단계 — 넓이 비를 무게로 바꾸기

문제의 넓이 조건을 $\triangle\mathrm{BCH}$ 를 $1$ 로 놓고 정리하면

$$\triangle\mathrm{CDH} : \triangle\mathrm{DBH} : \triangle\mathrm{BCH} = 3 : 2 : 1$$

입니다. 3절에 따라 각 삼각형의 넓이는 **그 삼각형에 들어 있지 않은 꼭짓점**의 무게입니다. 하나씩 맞춰 보면

- $\triangle\mathrm{CDH}$ 에는 $\mathrm{B}$ 가 없으므로, 넓이 $3$ 은 $\mathrm{B}$ 의 무게,
- $\triangle\mathrm{DBH}$ 에는 $\mathrm{C}$ 가 없으므로, 넓이 $2$ 는 $\mathrm{C}$ 의 무게,
- $\triangle\mathrm{BCH}$ 에는 $\mathrm{D}$ 가 없으므로, 넓이 $1$ 은 $\mathrm{D}$ 의 무게

입니다. 따라서 $\mathrm{H}$ 의 무게중심 좌표는 $(\mathrm{B} : \mathrm{C} : \mathrm{D}) = (3 : 2 : 1)$ 이고

$$\mathrm{H} = \frac{3\mathrm{B} + 2\mathrm{C} + \mathrm{D}}{6}$$

입니다. 벡터 식으로 쓰면 $3\overrightarrow{\mathrm{HB}} + 2\overrightarrow{\mathrm{HC}} + \overrightarrow{\mathrm{HD}} = \vec{0}$ 입니다.

![그림 6](040-barycentric-coordinates/fig-006.png)

평면 $\mathrm{BCD}$ 를 위에서 내려다본 그림입니다. 파란 삼각형 $\mathrm{CDH}$, 주황 삼각형 $\mathrm{DBH}$, 초록 삼각형 $\mathrm{BCH}$ 의 넓이가 $3 : 2 : 1$ 이고, 각 삼각형과 같은 색의 추가 맞은편 꼭짓점에 달려 있습니다. 가장 무거운 파란 추(무게 $3$)가 달린 $\mathrm{B}$ 쪽으로 빨간 점 $\mathrm{H}$ 가 끌려가 있습니다. 보라 점선이 $\mathrm{CM}$, 빨간 선분이 $\mathrm{H}$ 에서 $\mathrm{CM}$ 에 내린 수선 $\mathrm{HQ}$ 입니다.

### 2단계 — 삼수선의 정리로 $\mathrm{Q}$ 찾기

$\mathrm{Q}$ 는 공간의 점 $\mathrm{A}$ 에서 내린 수선의 발이라서 직접 찾기 어렵습니다. 그래서 평면 위의 문제로 바꿉니다.

**삼수선의 정리**에 따르면, $\overline{\mathrm{AH}} \perp$ (평면 $\mathrm{BCD}$) 이고 평면 위의 직선 $\mathrm{CM}$ 에 대해 $\overline{\mathrm{HQ}} \perp \overline{\mathrm{CM}}$ 이면 $\overline{\mathrm{AQ}} \perp \overline{\mathrm{CM}}$ 입니다. 그 이유는 직선 $\mathrm{CM}$ 이 $\mathrm{AH}$ 와도 수직이고(평면에 수직인 직선은 평면 위의 모든 직선과 수직) $\mathrm{HQ}$ 와도 수직이라서, 두 직선이 만드는 평면 $\mathrm{AHQ}$ 에 수직이고, 그 평면 안의 직선 $\mathrm{AQ}$ 와도 수직이기 때문입니다.

따라서 **$\mathrm{A}$ 에서 $\mathrm{CM}$ 에 내린 수선의 발은, $\mathrm{H}$ 에서 $\mathrm{CM}$ 에 내린 수선의 발과 같은 점**입니다. 이제 평면 $\mathrm{BCD}$ 안에서 $\overline{\mathrm{HQ}}$, 즉 $\mathrm{H}$ 에서 직선 $\mathrm{CM}$ 까지의 거리만 구하면 됩니다.

### 3단계 — $\overline{\mathrm{HQ}} = 2$

$\mathrm{BCD}$ 는 정삼각형이므로 중선 $\mathrm{CM}$ 은 $\mathrm{BD}$ 와 수직이고, $\mathrm{B}$ 와 $\mathrm{D}$ 에서 직선 $\mathrm{CM}$ 까지의 거리는 $\overline{\mathrm{BM}} = \overline{\mathrm{MD}} = 6$ 입니다. 직선 $\mathrm{CM}$ 까지의 부호 있는 거리를 $\mathrm{B}$ 쪽을 양수로 잡아 재면

$$d(\mathrm{B}) = 6, \qquad d(\mathrm{C}) = 0, \qquad d(\mathrm{D}) = -6$$

입니다($\mathrm{C}$ 는 직선 $\mathrm{CM}$ 위에 있습니다). 4절 끝의 성질에 따라 $\mathrm{H}$ 까지의 거리도 같은 무게의 가중평균이므로

$$d(\mathrm{H}) = \frac{3 \times 6 + 2 \times 0 + 1 \times (-6)}{6} = \frac{12}{6} = 2$$

입니다. 즉 $\overline{\mathrm{HQ}} = 2$ 이고, $\mathrm{H}$ 는 $\mathrm{CM}$ 의 $\mathrm{B}$ 쪽에 있습니다.

좌표로 확인해도 같습니다. $\mathrm{M}$ 을 원점, 직선 $\mathrm{BD}$ 를 $x$ 축으로 잡으면 $\mathrm{B}(-6,\ 0)$, $\mathrm{D}(6,\ 0)$, $\mathrm{C}(0,\ 6\sqrt{3})$ 이고

$$\mathrm{H} = \frac{3(-6,\ 0) + 2(0,\ 6\sqrt{3}) + (6,\ 0)}{6} = \left(\frac{-12}{6},\ \frac{12\sqrt{3}}{6}\right) = (-2,\ 2\sqrt{3})$$

입니다. 직선 $\mathrm{CM}$ 은 $y$ 축이므로 $\mathrm{Q} = (0,\ 2\sqrt{3})$, $\overline{\mathrm{HQ}} = 2$ 입니다. $\mathrm{Q}$ 의 $y$ 좌표 $2\sqrt{3}$ 은 $0$ 과 $6\sqrt{3}$ 사이이므로 $\mathrm{Q}$ 는 선분 $\mathrm{CM}$ 위에 있습니다. 덧붙여 $\mathrm{Q}$ 는 $\overline{\mathrm{CQ}} : \overline{\mathrm{QM}} = 4\sqrt{3} : 2\sqrt{3} = 2 : 1$ 인 점, 즉 **정삼각형 $\mathrm{BCD}$ 의 무게중심**입니다.

### 4단계 — 답

$\overline{\mathrm{AH}} \perp \overline{\mathrm{HQ}}$ 이므로 직각삼각형 $\mathrm{AHQ}$ 에서 피타고라스 정리로

$$\overline{\mathrm{AQ}} = \sqrt{\overline{\mathrm{AH}}^2 + \overline{\mathrm{HQ}}^2} = \sqrt{3^2 + 2^2} = \sqrt{13}$$

이고, 답은 ③ 입니다.

### python 으로 검산

공간좌표 $\mathrm{B}(-6,\ 0,\ 0)$, $\mathrm{D}(6,\ 0,\ 0)$, $\mathrm{C}(0,\ 6\sqrt{3},\ 0)$ 을 잡고, $\mathrm{H} = \frac{3\mathrm{B} + 2\mathrm{C} + \mathrm{D}}{6}$, $\mathrm{A} = \mathrm{H} + (0,\ 0,\ 3)$ 으로 놓은 뒤 python(numpy)으로 다음을 계산했습니다.

| 확인한 것 | 결과 |
|---|---|
| $\mathrm{H}$ 의 좌표 | $(-2,\ 3.4641\cdots,\ 0) = (-2,\ 2\sqrt{3},\ 0)$ |
| $\triangle\mathrm{CDH},\ \triangle\mathrm{DBH},\ \triangle\mathrm{BCH}$ (외적으로 계산) | $31.1769,\ 20.7846,\ 10.3923$, 비 $3 : 2 : 1$ |
| $\mathrm{A}$ 를 직선 $\mathrm{CM}$ 에 정사영한 점 $\mathrm{Q}$ | $(0,\ 3.4641\cdots,\ 0)$, $\mathrm{C}$ 에서 $\mathrm{M}$ 까지의 $\frac{2}{3}$ 지점 |
| $\overline{\mathrm{HQ}}$ | $2.0000$ |
| $\overline{\mathrm{AQ}}$ | $3.605551\cdots = \sqrt{13}$ |
| $\overrightarrow{\mathrm{QA}} \cdot \overrightarrow{\mathrm{CM}}$ | $0$ (반올림 오차 $10^{-15}$ 수준) |

넓이 비, $\overline{\mathrm{HQ}} = 2$, 답 $\sqrt{13}$ 이 모두 맞습니다.

<aside>

💡 이 문제의 핵심은 넓이 조건 두 개를 **$\mathrm{H} = \frac{3\mathrm{B} + 2\mathrm{C} + \mathrm{D}}{6}$ 한 줄로 바꾸는 것**입니다. 가중심 정리를 모르면 넓이 조건에서 $\mathrm{H}$ 의 위치를 찾느라 높이와 길이를 여러 번 계산해야 하지만, 넓이 비를 마주 보는 꼭짓점의 무게로 옮기면 나머지는 삼수선의 정리와 피타고라스 정리뿐입니다.

</aside>

## 6. 역사 한 토막

- 무게와 받침점까지의 거리를 곱한 값이 양쪽에서 같을 때 지렛대가 균형을 이룬다는 원리는, 기원전 3세기 아르키메데스가 『평면의 평형에 관하여』에서 증명했습니다. 같은 책에서 아르키메데스는 삼각형의 무게중심이 세 중선의 교점이라는 것도 다루었습니다.
- **1827년** 독일 수학자 아우구스트 페르디난트 뫼비우스(뫼비우스의 띠의 그 뫼비우스)가 『무게중심 계산』(Der barycentrische Calcul)을 펴내, 꼭짓점에 매단 무게로 점의 위치를 나타내는 방법, 즉 이 글의 무게중심 좌표를 처음으로 체계적으로 다루었습니다. "바리센트릭"(barycentric)은 그리스어로 "무거운"을 뜻하는 말에서 온 이름입니다.
- 오늘날 무게중심 좌표는 컴퓨터 그래픽에서 많이 쓰입니다. 화면의 물체는 작은 삼각형들로 이루어져 있는데, 삼각형 안의 한 점의 색을 세 꼭짓점의 색을 무게중심 좌표로 가중평균해서 정합니다.

## 한 줄 정리

<aside>

꼭짓점에 무게 $\alpha$, $\beta$, $\gamma$ 를 매단 평형점(가중중심)은 $\alpha\overrightarrow{\mathrm{PA}} + \beta\overrightarrow{\mathrm{PB}} + \gamma\overrightarrow{\mathrm{PC}} = \vec{0}$, 즉 $\mathrm{P} = \frac{\alpha\mathrm{A} + \beta\mathrm{B} + \gamma\mathrm{C}}{\alpha + \beta + \gamma}$ 이고, 각 꼭짓점의 무게는 **마주 보는 삼각형의 넓이**에 비례합니다(가중심 정리) — 그래서 넓이 비 $(\alpha : \beta : \gamma)$ 가 곧 그 점의 좌표(무게중심 좌표)이며, 2019 수능 가형 19번은 넓이 비 $3 : 2 : 1$ 을 $\mathrm{H} = \frac{3\mathrm{B} + 2\mathrm{C} + \mathrm{D}}{6}$ 로 읽으면 $\overline{\mathrm{HQ}} = 2$, $\overline{\mathrm{AQ}} = \sqrt{13}$ 이 바로 나옵니다.

</aside>
