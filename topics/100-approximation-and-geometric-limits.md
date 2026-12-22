# 모의고사 근사와 도형 극한

수능 수학에는 각 $\theta$ 가 $0$ 으로 갈 때 도형의 넓이나 길이가 어떻게 줄어드는지를 묻는 문항이 자주 나왔습니다. 이런 문항을 빠르게 푸는 요령이 **작은 각에서의 어림**입니다.

$$\sin\theta \approx \theta, \qquad \tan\theta \approx \theta, \qquad 1 - \cos\theta \approx \frac{\theta^2}{2}$$

이 글의 제목에 붙인 "모의고사 근사"는 시험장에서 답을 빨리 내려고 쓰는 바로 이 어림 계산을 가리킵니다.

이 글의 목표는 세 가지입니다. 첫째, 도형의 길이와 넓이에서 **가장 낮은 차수의 항("주요 항")만 남겨도 극한값이 정확히 나오는 이유**를 "차수 세기"로 보이겠습니다. 둘째, 그 방법으로 수능 문항 네 개를 풀겠습니다. 셋째, **주요 항끼리 지워질 때는 이 방법이 틀린 답을 낸다**는 함정과, 그때 한 차수 더 전개해서 바로잡는 방법을 2019학년도와 2023학년도 문항으로 보이겠습니다.

쓰는 도구는 앞 글 **sin x / x 는 왜 1 로 갈까** 에서 얻은 두 극한과 앞 글 **테일러 급수** 에서 얻은 $\sin x$, $\cos x$, $\ln(1+x)$ 의 급수입니다. 문항의 답은 모두 직접 풀어서 정답과 맞춰 보았고, python 으로 $\theta$ 를 아주 작게 넣어 극한값을 수치로 한 번 더 확인했습니다.

## 1. 세 가지 어림 — 단위원에서 보기

이 절의 목표는 세 어림 $\sin\theta \approx \theta$, $\tan\theta \approx \theta$, $1-\cos\theta \approx \frac{\theta^2}{2}$ 가 단위원에서 어떤 길이인지, 그리고 $\theta$ 를 줄이면 그 길이들이 **서로 다른 빠르기로** 줄어든다는 것을 보이는 것입니다.

![그림 1](100-approximation-and-geometric-limits/fig-001.png)

단위원에서 중심각이 $\theta$ 인 호(주황)의 길이는 라디안의 정의에 따라 정확히 $\theta$ 입니다. 파란 선분 $\mathrm{PH}$ 의 길이는 $\sin\theta$, 점 $\mathrm{A}$ 에서 세운 초록 접선 조각의 길이는 $\tan\theta$, 빨간 선분 $\mathrm{HA}$ 의 길이는 $1 - \cos\theta$ 입니다. 빨간 선분은 앞 글 **sin x / x 는 왜 1 로 갈까** 에서 본 "화살"의 높이입니다.

왼쪽($\theta = 0.6$)에서 오른쪽($\theta = 0.3$)으로 $\theta$ 를 반으로 줄이면, 파란 선분은 $0.565$ 에서 $0.296$ 으로, 초록 선분은 $0.684$ 에서 $0.309$ 로 거의 반이 됩니다. 그런데 빨간 선분은 $0.175$ 에서 $0.045$ 로 거의 $\frac14$ 이 됩니다. 파란 선분과 초록 선분은 $\theta$ 에 비례하고, 빨간 선분은 $\theta^2$ 에 비례하기 때문입니다.

앞 글 **sin x / x 는 왜 1 로 갈까** 에서 증명한 극한을 이 그림의 말로 옮기면 다음과 같습니다.

| 극한 | 어림 | 줄어드는 빠르기 |
|---|---|---|
| $\displaystyle\lim_{\theta\to0}\frac{\sin\theta}{\theta} = 1$ | $\sin\theta \approx \theta$ | $\theta$ 에 비례 |
| $\displaystyle\lim_{\theta\to0}\frac{\tan\theta}{\theta} = 1$ | $\tan\theta \approx \theta$ | $\theta$ 에 비례 |
| $\displaystyle\lim_{\theta\to0}\frac{1-\cos\theta}{\theta^2} = \frac12$ | $1-\cos\theta \approx \frac{\theta^2}{2}$ | $\theta^2$ 에 비례 |

지수와 로그에도 같은 꼴의 어림이 있습니다. 앞 글 **테일러 급수** 의 $e^x = 1 + x + \cdots$, $\ln(1+x) = x - \frac{x^2}{2} + \cdots$ 에서 첫 항만 남기면 $e^x - 1 \approx x$, $\ln(1+x) \approx x$ 입니다. 6절의 2011학년도 문항에서 이 어림을 씁니다.

## 2. 차수 세기 — 주요 항만 남겨도 되는 이유

이 절의 목표는 **극한을 구할 때 어림이 "대충"이 아니라 정확한 계산이 되는 조건**을 밝히는 것입니다. 먼저 말을 하나 정합니다.

<aside>

💡 $\theta \to 0$ 일 때 $\displaystyle\frac{f(\theta)}{\theta^n} \to a$ ($a \ne 0$) 이면, 이 글에서는 $f(\theta)$ 의 **차수**가 $n$ 이고 **주요 항**이 $a\theta^n$ 이라고 부르겠습니다. 예를 들어 $\sin\theta$ 는 차수 $1$, 주요 항 $\theta$ 이고, $1 - \cos\theta$ 는 차수 $2$, 주요 항 $\frac{\theta^2}{2}$ 입니다.

</aside>

차수는 $\theta$ 가 작아질 때 얼마나 빨리 $0$ 으로 가는지를 나타냅니다. 차수가 클수록 빨리 작아집니다.

![그림 2](100-approximation-and-geometric-limits/fig-002.png)

가로축과 세로축을 모두 로그 눈금으로 그리면 $c\,\theta^n$ 꼴의 그래프는 기울기가 $n$ 인 직선이 됩니다. 파란 곡선 $\sin\theta$, 빨간 곡선 $1-\cos\theta$, 보라 곡선 $\theta - \sin\theta$ 는 기울기가 차례로 $1$, $2$, $3$ 인 직선처럼 보이고, 각각 회색 점선 $\theta$, $\frac{\theta^2}{2}$, $\frac{\theta^3}{6}$ 과 거의 겹칩니다. $\theta = 0.01$ 에서 세 값은 약 $10^{-2}$, $5\times10^{-5}$, $1.7\times10^{-7}$ 로 자릿수부터 다릅니다. 보라 곡선은 7절에서 다시 나옵니다.

$f$ 의 차수가 $m$ 이고 주요 항이 $a\theta^m$, $g$ 의 차수가 $n$ 이고 주요 항이 $b\theta^n$ 이라고 하겠습니다. 차수 세기의 규칙은 다음 네 가지입니다.

1. **곱하기**: $fg$ 의 주요 항은 $ab\,\theta^{m+n}$ 입니다. 이유는 $\frac{f g}{\theta^{m+n}} = \frac{f}{\theta^m}\cdot\frac{g}{\theta^n} \to ab$ 이기 때문입니다. 즉 **차수는 더해지고 계수는 곱해집니다.**
2. **나누기**: 같은 이유로 $\frac{f}{g}$ 의 주요 항은 $\frac{a}{b}\theta^{m-n}$ 입니다.
3. **바꿔 넣기**: $\theta$ 자리에 $2\theta$, $\frac{\theta}{2}$ 처럼 차수 $1$ 인 식을 넣어도 주요 항끼리 바꿔 넣으면 됩니다. 예를 들어 $\frac{\sin 2\theta}{\theta} = 2\cdot\frac{\sin 2\theta}{2\theta} \to 2$ 이므로 $\sin 2\theta$ 의 주요 항은 $2\theta$ 입니다.
4. **더하기·빼기**: $m < n$ 이면 $f + g$ 의 주요 항은 $a\theta^m$ 입니다. $\frac{f + g}{\theta^m} = \frac{f}{\theta^m} + \theta^{n-m}\cdot\frac{g}{\theta^n} \to a + 0$ 이기 때문입니다. 즉 **더할 때는 낮은 차수가 이기고 높은 차수는 사라집니다.** $m = n$ 이면 주요 항은 $(a + b)\theta^m$ 인데, **$a + b = 0$ 이면 주요 항끼리 지워져서** 이 정보만으로는 $f + g$ 의 차수를 알 수 없습니다.

구하는 극한이 $\lim \frac{S(\theta)}{\theta^k}$ 꼴이면, $S(\theta)$ 의 주요 항 $c\,\theta^k$ 만 알면 답은 $c$ 입니다. 그리고 1~3번 규칙에 따라 주요 항은 **식의 각 조각을 주요 항으로 바꿔서 곱하고 나누기만 하면** 나옵니다. 이것이 어림이 극한에서 정확한 계산이 되는 이유입니다.

<aside>

⚠️ 곱하기·나누기에서는 언제든 각 조각을 주요 항으로 바꿔도 됩니다. 그러나 **더하기·빼기에서는 주요 항끼리 지워지지 않는지 먼저 확인해야 합니다.** 지워지면 다음 차수의 항이 주요 항이 되므로, 앞 글 **테일러 급수** 의 $\sin\theta = \theta - \frac{\theta^3}{6} + \cdots$, $\cos\theta = 1 - \frac{\theta^2}{2} + \frac{\theta^4}{24} - \cdots$ 처럼 한 차수 더 전개해야 합니다. 7~9절이 이 경우입니다.

</aside>

## 3. 넓이가 $\theta^4$ 꼴 — 2017학년도 가형 14번

> 그림과 같이 반지름의 길이가 $1$ 이고 중심각의 크기가 $\dfrac{\pi}{2}$ 인 부채꼴 $\mathrm{OAB}$ 가 있다. 호 $\mathrm{AB}$ 위의 점 $\mathrm{P}$ 에서 선분 $\mathrm{OA}$ 에 내린 수선의 발을 $\mathrm{H}$, 선분 $\mathrm{PH}$ 와 선분 $\mathrm{AB}$ 의 교점을 $\mathrm{Q}$ 라 하자. $\angle\mathrm{POH}=\theta$ 일 때, 삼각형 $\mathrm{AQH}$ 의 넓이를 $S(\theta)$ 라 하자. $\displaystyle\lim_{\theta\to 0+}\frac{S(\theta)}{\theta^4}$ 의 값은? (단, $0\lt\theta\lt\dfrac{\pi}{2}$) [$4$점]
>
> ① $\dfrac{1}{8}$ ② $\dfrac{1}{4}$ ③ $\dfrac{3}{8}$ ④ $\dfrac{1}{2}$ ⑤ $\dfrac{5}{8}$

원래 문항에는 그림이 함께 있습니다. 아래 그림 3이 문장대로 직접 그린 것입니다. 이 문항의 목표는 넓이가 $\theta^4$ 에 비례한다는 것을 보이고 그 계수를 구하는 것입니다.

![그림 3](100-approximation-and-geometric-limits/fig-003.png)

주황 삼각형이 $\mathrm{AQH}$ 이고, 두 빨간 변 $\mathrm{HA}$, $\mathrm{HQ}$ 의 길이가 모두 $1 - \cos\theta$ 입니다. 왼쪽($\theta = 0.6$)에서 오른쪽($\theta = 0.3$)으로 $\theta$ 를 반으로 줄이면, 빨간 변은 약 $\frac14$ 로, 주황 삼각형의 넓이는 $0.01525$ 에서 $0.00100$ 으로 약 $\frac{1}{16}$ 로 줄어듭니다. 넓이가 $\theta^4$ 에 비례하기 때문입니다.

**길이 구하기** — $\mathrm{O}$ 를 원점, $\mathrm{A}(1,\ 0)$, $\mathrm{B}(0,\ 1)$ 로 놓으면 $\mathrm{P}(\cos\theta,\ \sin\theta)$, $\mathrm{H}(\cos\theta,\ 0)$ 입니다. 선분 $\mathrm{AB}$ 는 직선 $x + y = 1$ 위에 있으므로 $\mathrm{Q}(\cos\theta,\ 1 - \cos\theta)$ 입니다. 따라서

$$\overline{\mathrm{AH}} = 1 - \cos\theta, \qquad \overline{\mathrm{QH}} = 1 - \cos\theta, \qquad S(\theta) = \frac12(1 - \cos\theta)^2$$

입니다. $\angle\mathrm{OAB} = \frac{\pi}{4}$ 라서 삼각형 $\mathrm{AQH}$ 가 직각이등변삼각형이 되는 것입니다.

**차수 세기** — $1 - \cos\theta$ 는 차수 $2$, 주요 항 $\frac{\theta^2}{2}$ 이고, 제곱하면 곱하기 규칙에 따라 차수 $4$, 주요 항 $\frac{\theta^4}{4}$ 입니다. 따라서

$$S(\theta) \approx \frac12\cdot\left(\frac{\theta^2}{2}\right)^2 = \frac{\theta^4}{8}, \qquad \lim_{\theta\to0+}\frac{S(\theta)}{\theta^4} = \frac18$$

이고 답은 ① 입니다. (python 으로 $\theta = 0.001$ 에서 계산하면 $\frac{S(\theta)}{\theta^4} \approx 0.12499998$ 입니다.)

## 4. 넓이가 $\frac{\theta^3}{4}$ — 2008학년도 가형 28번

> 그림과 같이 양수 $\theta$ 에 대하여 $\angle\mathrm{ABC}=\angle\mathrm{ACB}=\theta$ 이고 $\overline{\mathrm{BC}}=2$ 인 이등변삼각형 $\mathrm{ABC}$ 가 있다. 삼각형 $\mathrm{ABC}$ 의 내접원의 중심을 $\mathrm{O}$, 선분 $\mathrm{AB}$ 와 내접원이 만나는 점을 $\mathrm{D}$, 선분 $\mathrm{AC}$ 와 내접원이 만나는 점을 $\mathrm{E}$ 라 하자. 삼각형 $\mathrm{OED}$ 의 넓이를 $S(\theta)$ 라 할 때, $\displaystyle\lim_{\theta\to+0}\frac{S(\theta)}{\theta^3}$ 의 값은? [$3$점]
>
> ① $\dfrac{1}{8}$ ② $\dfrac{1}{4}$ ③ $\dfrac{3}{8}$ ④ $\dfrac{1}{2}$ ⑤ $\dfrac{5}{8}$

이 문항은 도형 극한의 가장 전형적인 모양입니다. 목표는 **두 변의 길이와 끼인각을 각각 주요 항으로 바꾸면 넓이의 주요 항 $\frac{\theta^3}{4}$ 이 바로 나온다**는 것을 보이는 것입니다.

![그림 4](100-approximation-and-geometric-limits/fig-004.png)

파란 원이 내접원이고, 주황 삼각형이 $\mathrm{OED}$ 입니다. 초록 선분은 내접원의 반지름 $r$ 이고, 회색 점선은 각 $\mathrm{B}$ 의 이등분선입니다. 빨간 표시는 $\angle\mathrm{DOE} = 2\theta$ 입니다. $\theta = 0.5$ 에서 실제 넓이는 $0.0274$, 주요 항 $\frac{\theta^3}{4}$ 은 $0.0312$ 로 아직 차이가 있지만, $\theta$ 가 작아질수록 둘의 비는 $1$ 로 갑니다.

**반지름** — 내접원의 중심은 각의 이등분선 위에 있고, 이등변삼각형이라 $\mathrm{BC}$ 의 중점 바로 위에 있습니다. 점 $\mathrm{B}$ 에서 그 중점까지의 거리가 $1$ 이고 이등분선이 밑변과 이루는 각이 $\frac{\theta}{2}$ 이므로

$$r = \tan\frac{\theta}{2}$$

입니다.

**끼인각** — 사각형 $\mathrm{ADOE}$ 에서 $\angle\mathrm{ADO} = \angle\mathrm{AEO} = \frac{\pi}{2}$ (접선은 반지름에 수직) 이고 $\angle\mathrm{A} = \pi - 2\theta$ 이므로, 네 각의 합 $2\pi$ 에서 $\angle\mathrm{DOE} = \pi - \angle\mathrm{A} = 2\theta$ 입니다.

**차수 세기** — 넓이는 두 변과 끼인각으로

$$S(\theta) = \frac12 r^2 \sin 2\theta = \frac12\tan^2\frac{\theta}{2}\,\sin 2\theta$$

입니다. $\tan\frac{\theta}{2}$ 는 주요 항 $\frac{\theta}{2}$ (차수 $1$), $\sin 2\theta$ 는 주요 항 $2\theta$ (차수 $1$) 이므로, 곱하기 규칙에 따라

$$S(\theta) \approx \frac12\cdot\left(\frac{\theta}{2}\right)^2\cdot 2\theta = \frac{\theta^3}{4}, \qquad \lim_{\theta\to+0}\frac{S(\theta)}{\theta^3} = \frac14$$

이고 답은 ② 입니다. (python 으로 $\theta = 0.001$ 에서 $0.24999988$ 입니다.) 반지름 두 개(차수 $1 + 1$)와 각 하나(차수 $1$)를 곱했으니 차수 $3$ 이 되는 것이 처음부터 보입니다.

## 5. 차수 다섯 — 2018학년도 가형 17번

> 그림과 같이 한 변의 길이가 $1$ 인 마름모 $\mathrm{ABCD}$ 가 있다. 점 $\mathrm{C}$ 에서 선분 $\mathrm{AB}$ 의 연장선에 내린 수선의 발을 $\mathrm{E}$, 점 $\mathrm{E}$ 에서 선분 $\mathrm{AC}$ 에 내린 수선의 발을 $\mathrm{F}$, 선분 $\mathrm{EF}$ 와 선분 $\mathrm{BC}$ 의 교점을 $\mathrm{G}$ 라 하자. $\angle\mathrm{DAB}=\theta$ 일 때, 삼각형 $\mathrm{CFG}$ 의 넓이를 $S(\theta)$ 라 하자. $\displaystyle\lim_{\theta\to 0+}\frac{S(\theta)}{\theta^5}$ 의 값은? (단, $0\lt\theta\lt\dfrac{\pi}{2}$) [$4$점]
>
> ① $\dfrac{1}{24}$ ② $\dfrac{1}{20}$ ③ $\dfrac{1}{16}$ ④ $\dfrac{1}{12}$ ⑤ $\dfrac{1}{8}$

이 문항의 목표는 차수가 $5$ 나 되는 아주 작은 넓이도 **직각삼각형을 차례로 따라가며 길이마다 차수를 세면** 쉽게 구해진다는 것을 보이는 것입니다.

![그림 5](100-approximation-and-geometric-limits/fig-005.png)

왼쪽은 $\theta = 0.5$ 일 때의 마름모이고, 파란 선분이 $\mathrm{CE}$, 초록 선분이 $\mathrm{EF}$ 입니다. 주황 삼각형 $\mathrm{CFG}$ 는 너무 작아서 점 $\mathrm{C}$ 옆에 겨우 보이므로, 빨간 점선 상자 안을 오른쪽에 크게 그렸습니다. 오른쪽 그림의 빨간 표시가 $\angle\mathrm{FCG} = \frac{\theta}{2}$ 입니다. 이 큰 $\theta$ 에서도 넓이가 $0.0018$ 정도로 작은 것이 차수 $5$ 의 뜻입니다.

**각 두 개** — 마름모의 대각선은 꼭짓점의 각을 이등분하므로 $\angle\mathrm{CAB} = \frac{\theta}{2}$ 입니다. 또 $\mathrm{BC} \parallel \mathrm{AD}$ 이므로 엇각으로 $\angle\mathrm{ACB} = \angle\mathrm{CAD} = \frac{\theta}{2}$ 입니다.

**길이를 차례로** — 세 직각삼각형을 따라가며 길이와 차수를 구합니다.

| 길이 | 구하는 곳 | 값 | 주요 항 | 차수 |
|---|---|---|---|---|
| $\overline{\mathrm{CE}}$ | 점 $\mathrm{C}$ 의 높이 | $\sin\theta$ | $\theta$ | $1$ |
| $\overline{\mathrm{CF}}$ | 직각삼각형 $\mathrm{CFE}$, $\angle\mathrm{ECF} = \frac{\pi}{2} - \frac{\theta}{2}$ | $\sin\theta\,\sin\frac{\theta}{2}$ | $\frac{\theta^2}{2}$ | $2$ |
| $\overline{\mathrm{FG}}$ | 직각삼각형 $\mathrm{CFG}$, $\angle\mathrm{FCG} = \frac{\theta}{2}$ | $\overline{\mathrm{CF}}\tan\frac{\theta}{2}$ | $\frac{\theta^3}{4}$ | $3$ |

두 번째 줄은 직각삼각형 $\mathrm{ACE}$ 에서 $\angle\mathrm{ACE} = \frac{\pi}{2} - \frac{\theta}{2}$ 이고, $\overline{\mathrm{CF}} = \overline{\mathrm{CE}}\cos\left(\frac{\pi}{2} - \frac{\theta}{2}\right) = \sin\theta\,\sin\frac{\theta}{2}$ 이기 때문입니다.

**차수 세기** — 삼각형 $\mathrm{CFG}$ 는 $\mathrm{F}$ 에서 직각이므로

$$S(\theta) = \frac12\,\overline{\mathrm{CF}}\cdot\overline{\mathrm{FG}} \approx \frac12\cdot\frac{\theta^2}{2}\cdot\frac{\theta^3}{4} = \frac{\theta^5}{16}, \qquad \lim_{\theta\to0+}\frac{S(\theta)}{\theta^5} = \frac{1}{16}$$

이고 답은 ③ 입니다. (python 으로 $\theta = 0.001$ 에서 $0.06249998$ 입니다.) 정확한 식 $S(\theta) = \frac12\sin^2\theta\,\sin^2\frac{\theta}{2}\,\tan\frac{\theta}{2}$ 를 끝까지 적지 않아도, 표의 마지막 열만 보면 차수가 $2 + 3 = 5$ 라는 것이 보입니다.

## 6. 로그도 같은 방법 — 2011학년도 가형 30번

> 좌표평면에서 그림과 같이 원 $x^2+y^2=1$ 위의 점 $\mathrm{P}$ 에 대하여 선분 $\mathrm{OP}$ 가 $x$ 축의 양의 방향과 이루는 각의 크기를 $\theta\ \left(0\lt\theta\lt\dfrac{\pi}{4}\right)$ 라 하자. 점 $\mathrm{P}$ 를 지나고 $x$ 축에 평행한 직선이 곡선 $y=e^x-1$ 과 만나는 점을 $\mathrm{Q}$ 라 하고, 점 $\mathrm{Q}$ 에서 $x$ 축에 내린 수선의 발을 $\mathrm{R}$ 라 하자. 선분 $\mathrm{OP}$ 와 선분 $\mathrm{QR}$ 의 교점을 $\mathrm{T}$ 라 할 때, 삼각형 $\mathrm{ORT}$ 의 넓이를 $S(\theta)$ 라 하자. $\displaystyle\lim_{\theta\to +0}\frac{S(\theta)}{\theta^3}=a$ 일 때, $60a$ 의 값을 구하시오. [$4$점]

이 문항의 목표는 삼각함수가 아닌 $\ln(1 + x) \approx x$ 도 같은 규칙으로 쓸 수 있다는 것을 보이는 것입니다.

![그림 6](100-approximation-and-geometric-limits/fig-006.png)

파란 곡선이 $y = e^x - 1$ 이고, 파란 점선은 원점에서의 접선 $y = x$ 입니다. 원점 근처에서 파란 곡선과 파란 점선이 거의 겹치는 것이 $e^x - 1 \approx x$ 의 뜻입니다. 주황 삼각형이 $\mathrm{ORT}$ 이고, 빨간 선분이 밑변 $\mathrm{OR}$ 입니다.

**길이 구하기** — 점 $\mathrm{Q}$ 의 높이는 점 $\mathrm{P}$ 의 높이 $\sin\theta$ 와 같으므로 $e^x - 1 = \sin\theta$ 에서 $\overline{\mathrm{OR}} = \ln(1 + \sin\theta)$ 입니다. 점 $\mathrm{T}$ 는 기울기 $\tan\theta$ 인 직선 $\mathrm{OP}$ 위에 있으므로 $\overline{\mathrm{RT}} = \overline{\mathrm{OR}}\tan\theta$ 입니다. 따라서

$$S(\theta) = \frac12\,\{\ln(1 + \sin\theta)\}^2\tan\theta$$

입니다.

**차수 세기** — $\ln(1 + \sin\theta)$ 는 바꿔 넣기 규칙으로 처리합니다. $u = \sin\theta$ 로 놓으면

$$\frac{\ln(1 + \sin\theta)}{\theta} = \frac{\ln(1 + u)}{u}\cdot\frac{\sin\theta}{\theta} \to 1 \times 1$$

이므로 주요 항은 $\theta$ 입니다. 따라서

$$S(\theta) \approx \frac12\cdot\theta^2\cdot\theta = \frac{\theta^3}{2}, \qquad a = \frac12, \qquad 60a = 30$$

입니다. (python 으로 $\theta = 0.001$ 에서 $\frac{60S(\theta)}{\theta^3} \approx 29.970$, $\theta = 0.00001$ 에서 $29.9997$ 입니다.)

## 7. 함정 — 활꼴 넓이

이 절의 목표는 **빼기에서 주요 항끼리 지워지면 어림이 $0$ 이라는 틀린 답을 낸다**는 것을 가장 간단한 예로 보이는 것입니다. 반지름이 $1$ 이고 중심각이 $\theta$ 인 부채꼴에서 삼각형을 뺀 **활꼴**의 넓이를 생각합니다.

$$(\text{활꼴}) = (\text{부채꼴}) - (\text{삼각형}) = \frac{\theta}{2} - \frac{\sin\theta}{2} = \frac{\theta - \sin\theta}{2}$$

![그림 7](100-approximation-and-geometric-limits/fig-007.png)

왼쪽 그림에서 파란 부분이 삼각형 $\mathrm{OAP}$, 보라 부분이 활꼴입니다. 부채꼴은 둘을 합친 것입니다. 오른쪽 그래프의 보라 곡선은 활꼴의 넓이를 $\theta^3$ 으로 나눈 값이고, $\theta$ 가 $0$ 으로 갈수록 보라 점선 $\frac{1}{12}$ 로 다가갑니다. 빨간 선은 $\sin\theta \approx \theta$ 를 그대로 넣었을 때 나오는 틀린 값 $0$ 입니다.

**틀린 어림** — $\sin\theta$ 를 주요 항 $\theta$ 로 바꾸면 활꼴은 $\frac{\theta - \theta}{2} = 0$ 이 되고, $\displaystyle\lim\frac{(\text{활꼴})}{\theta^3}$ 도 $0$ 이 됩니다. 이 계산이 틀린 이유는 2절의 4번 규칙에 있습니다. 부채꼴의 주요 항 $\frac{\theta}{2}$ 와 삼각형의 주요 항 $\frac{\theta}{2}$ 가 **서로 지워졌으므로**, 활꼴의 크기는 그 다음 차수의 항이 정합니다. 주요 항만 남긴 어림은 그 항을 버렸으니 답을 낼 수 없습니다.

**한 차수 더** — 앞 글 **테일러 급수** 의 $\sin\theta = \theta - \frac{\theta^3}{6} + \frac{\theta^5}{120} - \cdots$ 를 한 항 더 넣으면

$$\frac{\theta - \sin\theta}{2} = \frac12\left(\frac{\theta^3}{6} - \frac{\theta^5}{120} + \cdots\right) \approx \frac{\theta^3}{12}, \qquad \lim_{\theta\to0}\frac{\theta - \sin\theta}{2\theta^3} = \frac{1}{12}$$

입니다. (python 으로 $\theta = 0.001$ 에서 $0.08333333$ 입니다.) 그림 2의 보라 곡선이 회색 점선 $\frac{\theta^3}{6}$ 과 겹쳤던 것이 바로 이 계산입니다.

<aside>

💡 활꼴은 차수가 $3$ 이라서, **차수 $1$ 인 넓이와 더해질 때는 반대로 버려도 됩니다.** 2022학년도 미적분 29번(10절 표)의 $f(\theta)$ 는 삼각형과 중심각 $4\theta$ 인 활꼴을 합친 넓이인데, 삼각형이 차수 $1$ 이고 활꼴이 차수 $3$ 이라 활꼴은 극한에 아무 영향을 주지 않습니다. 같은 활꼴이 어떤 문항에서는 답을 정하고 어떤 문항에서는 사라지는 것은 모두 4번 규칙 하나로 설명됩니다.

</aside>

## 8. 상수가 지워지는 경우 — 2019학년도 가형 18번

> 그림과 같이 $\overline{\mathrm{AB}}=1$, $\angle\mathrm{B}=\dfrac{\pi}{2}$ 인 직각삼각형 $\mathrm{ABC}$ 에서 $\angle\mathrm{C}$ 를 이등분하는 직선과 선분 $\mathrm{AB}$ 의 교점을 $\mathrm{D}$, 중심이 $\mathrm{A}$ 이고 반지름의 길이가 $\overline{\mathrm{AD}}$ 인 원과 선분 $\mathrm{AC}$ 의 교점을 $\mathrm{E}$ 라 하자. $\angle\mathrm{A}=\theta$ 일 때, 부채꼴 $\mathrm{ADE}$ 의 넓이를 $S(\theta)$, 삼각형 $\mathrm{BCE}$ 의 넓이를 $T(\theta)$ 라 하자. $\displaystyle\lim_{\theta\to 0+}\frac{\{S(\theta)\}^2}{T(\theta)}$ 의 값은? [$4$점]
>
> ① $\dfrac{1}{4}$ ② $\dfrac{1}{2}$ ③ $\dfrac{3}{4}$ ④ $1$ ⑤ $\dfrac{5}{4}$

이 문항의 목표는 **길이 $1$ 에 가까운 두 선분의 차**처럼 상수끼리 지워지는 곳에서는 차수 $1$ 의 항까지 챙겨야 한다는 것을 보이는 것입니다. 7절의 함정이 한 단계 낮은 차수에서 일어나는 예입니다.

![그림 8](100-approximation-and-geometric-limits/fig-008.png)

주황 부채꼴이 $\mathrm{ADE}$, 파란 삼각형이 $\mathrm{BCE}$ 이고, 회색 점선이 각 $\mathrm{C}$ 의 이등분선 $\mathrm{CD}$ 입니다. 빨간 선분 $\mathrm{CE}$ 는 길이가 $1$ 에 가까운 $\overline{\mathrm{AC}}$ 에서 역시 $1$ 에 가까운 $\overline{\mathrm{AE}} = \overline{\mathrm{AD}}$ 를 뺀 길이입니다. $\theta$ 가 작아지면 점 $\mathrm{E}$ 가 점 $\mathrm{C}$ 로 다가가서 빨간 선분과 파란 삼각형이 함께 작아집니다.

**부채꼴** — 각의 이등분선의 성질로 $\overline{\mathrm{AD}} : \overline{\mathrm{DB}} = \overline{\mathrm{CA}} : \overline{\mathrm{CB}}$ 입니다. $\overline{\mathrm{CA}} = \frac{1}{\cos\theta}$, $\overline{\mathrm{CB}} = \tan\theta = \frac{\sin\theta}{\cos\theta}$ 이므로 비는 $1 : \sin\theta$ 이고

$$\overline{\mathrm{AD}} = \frac{1}{1 + \sin\theta}, \qquad S(\theta) = \frac12\,\overline{\mathrm{AD}}^2\,\theta \approx \frac{\theta}{2}$$

입니다. $\overline{\mathrm{AD}}$ 는 $1$ 로 가므로 곱하기에서는 $1$ 로 바꿔도 됩니다.

**삼각형** — 점 $\mathrm{E}$ 에서 직선 $\mathrm{BC}$ 까지의 거리는 $\overline{\mathrm{CE}}\sin(\angle\mathrm{C}) = \overline{\mathrm{CE}}\cos\theta$ 이므로

$$T(\theta) = \frac12\cdot\overline{\mathrm{BC}}\cdot\overline{\mathrm{CE}}\cos\theta = \frac12\sin\theta\cdot\overline{\mathrm{CE}}$$

입니다. 여기서 $\overline{\mathrm{CE}} = \overline{\mathrm{AC}} - \overline{\mathrm{AD}}$ 가 빼기입니다. 두 길이를 주요 항 $1$ 로만 바꾸면 $\overline{\mathrm{CE}} \approx 1 - 1 = 0$ 이 되어 틀립니다. 통분해서 보면

$$\overline{\mathrm{CE}} = \frac{1}{\cos\theta} - \frac{1}{1 + \sin\theta} = \frac{(1 - \cos\theta) + \sin\theta}{\cos\theta\,(1 + \sin\theta)}$$

이고, 분자는 차수 $2$ 인 $1 - \cos\theta$ 와 차수 $1$ 인 $\sin\theta$ 의 합이라 **낮은 차수가 이겨서** 주요 항이 $\theta$ 입니다. 분모는 $1$ 로 갑니다. 따라서 $\overline{\mathrm{CE}} \approx \theta$, $T(\theta) \approx \frac{\theta^2}{2}$ 입니다.

**답** —

$$\frac{\{S(\theta)\}^2}{T(\theta)} \approx \frac{\theta^2/4}{\theta^2/2} = \frac12$$

이므로 답은 ② 입니다. (python 으로 $\theta = 0.001$ 에서 $0.49825$, $\theta = 0.00001$ 에서 $0.4999825$ 입니다. 다가가는 빠르기가 앞 문항들보다 느린 것은 버린 항이 $\theta$ 한 차수만 높기 때문입니다.)

## 9. 첫 항이 지워지는 경우 — 2023학년도 미적분 28번

> 그림과 같이 중심이 $\mathrm{O}$ 이고 길이가 $2$ 인 선분 $\mathrm{AB}$ 를 지름으로 하는 반원 위에 $\angle\mathrm{AOC}=\dfrac{\pi}{2}$ 인 점 $\mathrm{C}$ 가 있다. 호 $\mathrm{BC}$ 위에 점 $\mathrm{P}$ 와 호 $\mathrm{CA}$ 위에 점 $\mathrm{Q}$ 를 $\overline{\mathrm{PB}}=\overline{\mathrm{QC}}$ 가 되도록 잡고, 선분 $\mathrm{AP}$ 위에 점 $\mathrm{R}$ 를 $\angle\mathrm{CQR}=\dfrac{\pi}{2}$ 가 되도록 잡는다. 선분 $\mathrm{AP}$ 와 선분 $\mathrm{CO}$ 의 교점을 $\mathrm{S}$ 라 하자. $\angle\mathrm{PAB}=\theta$ 일 때, 삼각형 $\mathrm{POB}$ 의 넓이를 $f(\theta)$, 사각형 $\mathrm{CQRS}$ 의 넓이를 $g(\theta)$ 라 하자. $\displaystyle\lim_{\theta\to 0+}\frac{3f(\theta)-2g(\theta)}{\theta^2}$ 의 값은? (단, $0\lt\theta\lt\dfrac{\pi}{4}$) [$4$점]
>
> ① $1$ ② $2$ ③ $3$ ④ $4$ ⑤ $5$

이 문항의 목표는 **문제 자체가 주요 항끼리 지워지도록 짜여 있어서**, 주요 항만 남기는 습관으로는 풀 수 없다는 것을 보이는 것입니다. $3f$ 와 $2g$ 는 둘 다 주요 항이 $3\theta$ 라서, 그 차의 크기는 $\theta^2$ 의 항이 정합니다.

![그림 9](100-approximation-and-geometric-limits/fig-009.png)

왼쪽 그림에서 파란 삼각형이 $\mathrm{POB}$, 주황 사각형이 $\mathrm{CQRS}$ 입니다. 보라 점선 $\mathrm{AC}$, $\mathrm{AQ}$ 는 아래에서 사각형의 넓이를 세 삼각형으로 나눌 때 쓰는 선입니다. 오른쪽 그래프에서 파란 곡선 $3f(\theta)$ 와 주황 곡선 $2g(\theta)$ 는 $\theta = 0$ 근처에서 거의 겹치고, 둘의 차인 빨간 곡선은 빨간 점선 $2\theta^2$ 을 따라 $0$ 으로 갑니다. 즉 두 넓이의 주요 항이 같아서, 차는 한 차수 높은 $\theta^2$ 꼴로만 남습니다.

### 1단계 — 점의 위치와 $f(\theta)$

$\mathrm{O}$ 를 원점, $\mathrm{A}(-1,\ 0)$, $\mathrm{B}(1,\ 0)$, $\mathrm{C}(0,\ 1)$ 로 놓습니다.

- 중심각은 원주각의 $2$ 배이므로 $\angle\mathrm{POB} = 2\theta$ 이고, $f(\theta) = \frac12\sin 2\theta$ 입니다.
- 현 $\mathrm{PB}$ 의 길이는 $2\sin\theta$ 이고, $\overline{\mathrm{QC}} = \overline{\mathrm{PB}}$ 이므로 $\angle\mathrm{COQ} = 2\theta$ 입니다. 그래서 $\angle\mathrm{AOQ} = \frac{\pi}{2} - 2\theta$ 입니다.
- 점 $\mathrm{S}$ 는 직선 $\mathrm{AP}$ 가 $y$ 축과 만나는 점이라 $\overline{\mathrm{OS}} = \tan\theta$, $\overline{\mathrm{CS}} = 1 - \tan\theta$ 입니다.

### 2단계 — 사각형을 세 삼각형으로

보라 점선으로 나누면 사각형 $\mathrm{CQRS}$ 는 삼각형 $\mathrm{ACS}$ 에 삼각형 $\mathrm{AQC}$ 를 붙이고 삼각형 $\mathrm{AQR}$ 를 떼어 낸 것입니다.

$$g(\theta) = \triangle\mathrm{ACS} + \triangle\mathrm{AQC} - \triangle\mathrm{AQR}$$

- **$\triangle\mathrm{ACS}$**: 밑변 $\overline{\mathrm{CS}} = 1 - \tan\theta$, 높이 $\overline{\mathrm{OA}} = 1$ 이므로 넓이는 $\frac{1 - \tan\theta}{2}$ 입니다.
- **$\triangle\mathrm{AQC}$**: $\angle\mathrm{ACQ}$ 는 호 $\mathrm{AQ}$ 에 대한 원주각이라 $\frac12\left(\frac{\pi}{2} - 2\theta\right) = \frac{\pi}{4} - \theta$ 입니다. $\overline{\mathrm{AC}} = \sqrt2$, $\overline{\mathrm{CQ}} = 2\sin\theta$ 이므로 넓이는 $\frac12\cdot\sqrt2\cdot 2\sin\theta\cdot\sin\left(\frac{\pi}{4} - \theta\right) = \sin\theta(\cos\theta - \sin\theta)$ 입니다.
- **$\triangle\mathrm{AQR}$**: $\angle\mathrm{QOP} = 2\theta + \left(\frac{\pi}{2} - 2\theta\right) = \frac{\pi}{2}$ 이므로 원주각 $\angle\mathrm{QAR} = \frac{\pi}{4}$ 입니다. 또 $\angle\mathrm{AQC}$ 는 점 $\mathrm{B}$ 쪽 호 $\mathrm{AC}$ (중심각 $\frac{3\pi}{2}$) 에 대한 원주각이라 $\frac{3\pi}{4}$ 이고, 여기서 직각 $\angle\mathrm{CQR}$ 를 빼면 $\angle\mathrm{AQR} = \frac{\pi}{4}$ 입니다. 두 밑각이 모두 $\frac{\pi}{4}$ 이므로 삼각형 $\mathrm{AQR}$ 는 $\mathrm{R}$ 에서 직각인 직각이등변삼각형이고, 넓이는 $\frac{\overline{\mathrm{AQ}}^2}{4}$ 입니다. $\overline{\mathrm{AQ}} = 2\sin\left(\frac{\pi}{4} - \theta\right)$ 이므로 넓이는 $\sin^2\left(\frac{\pi}{4} - \theta\right) = \frac{1 - \sin 2\theta}{2}$ 입니다.

세 넓이를 모으면

$$g(\theta) = \frac{1 - \tan\theta}{2} + \sin\theta\cos\theta - \sin^2\theta - \frac{1 - \sin 2\theta}{2} = \sin 2\theta - \sin^2\theta - \frac12\tan\theta$$

입니다.

### 3단계 — 함정: 주요 항만 남기면 $0$

$g(\theta)$ 의 각 조각을 주요 항으로 바꾸면 $\sin 2\theta \approx 2\theta$, $\frac12\tan\theta \approx \frac{\theta}{2}$ 이고 $\sin^2\theta$ 는 차수 $2$ 라 버려지므로 $g(\theta) \approx \frac{3\theta}{2}$ 입니다. 그러면

$$3f(\theta) - 2g(\theta) \approx 3\theta - 3\theta = 0$$

이 되어 극한이 $0$ 이라는 틀린 답이 나옵니다. 선택지에는 $0$ 이 없으므로, 주요 항만 남기는 습관대로 풀면 고를 답이 없습니다.

### 4단계 — 정확한 식으로 답

빼기를 어림하기 전에 정확한 식에서 먼저 정리합니다.

$$3f(\theta) - 2g(\theta) = \frac32\sin 2\theta - 2\sin 2\theta + 2\sin^2\theta + \tan\theta = 2\sin^2\theta + \left(\tan\theta - \sin\theta\cos\theta\right)$$

괄호 안은 주요 항 $\theta$ 끼리 지워지는 부분입니다. 정확히 정리하면

$$\tan\theta - \sin\theta\cos\theta = \frac{\sin\theta\,(1 - \cos^2\theta)}{\cos\theta} = \frac{\sin^3\theta}{\cos\theta}$$

로 차수가 $3$ 입니다. 따라서

$$\frac{3f(\theta) - 2g(\theta)}{\theta^2} = 2\left(\frac{\sin\theta}{\theta}\right)^2 + \frac{\sin^3\theta}{\theta^2\cos\theta} \to 2 + 0 = 2$$

이고 답은 ② $2$ 입니다. (python 으로 $\theta = 0.001$ 에서 $2.000999$ 입니다.)

<aside>

✅ 급수로 보아도 같습니다. $\tan\theta$ 와 $\sin 2\theta$ 는 원점 대칭인 홀함수라서 앞 글 **테일러 급수** 에서 본 $\sin x$ 처럼 **홀수 차수의 항만** 있습니다. 그래서 $\theta$ 항이 지워진 뒤 남는 것은 $\theta^3$ 항부터이고, $\theta^2$ 의 계수는 $2\sin^2\theta$ 에서만 나옵니다. 이것을 처음부터 알면 $g(\theta) = \frac{3\theta}{2} - \theta^2 + (\theta^3 \text{ 이상})$ 까지 한 차수 더 적어서 $3f - 2g \approx 3\theta - \left(3\theta - 2\theta^2\right) = 2\theta^2$ 으로 풀 수도 있습니다.

</aside>

## 10. 요즘 수능과 더 풀어 볼 문항

이 절의 목표는 이런 문항이 수능에 언제 나왔는지 정리하고, 이 글에서 자세히 풀지 않은 문항을 모아 두는 것입니다.

수능 기출 원문을 확인한 범위에서, $\theta$ 를 극한으로 보내며 도형의 넓이나 길이를 묻는 문항은 2008학년도부터 2023학년도까지 해마다 한 문항씩, 모두 $16$ 문항이 있습니다. **2024학년도부터 2026학년도까지의 수능에는 이런 문항이 나오지 않았습니다.**

이 글에서 푼 문항을 견주어 보면, 2008학년도와 2017학년도 문항은 길이마다 주요 항을 곱하기만 하면 답이 나옵니다. 2019학년도 문항에는 상수끼리 지워지는 빼기가 들어 있고, 2023학년도 문항은 묻는 식 $3f(\theta) - 2g(\theta)$ 자체에서 **주요 항끼리 지워지므로** 어림을 한 차수 더 밀고 나가야 합니다. 그래서 주요 항만 남기는 어림은 계산을 빠르게 해 주는 도구이고, 빼기가 나올 때마다 지워지는 항이 없는지 확인하는 습관이 함께 있어야 합니다.

이 글에서 자세히 풀지 않은 열 문항은 다음과 같습니다. 답은 기출 원문의 정답입니다.

| 문항 | 배점 | 답 | 비고 |
|---|---|---|---|
| 2022 미적분 29 | $4$ | $11$ | 활꼴(차수 $3$)은 삼각형(차수 $1$) 옆에서 버려짐 (7절 상자) |
| 2021 가 24 | $3$ | $60$ | |
| 2020 가 24 | $3$ | $2$ | 각 대신 $t \to 0+$ |
| 2016 B 28 | $4$ | $30$ | $\ln(x+1)$ 이 나옴 (6절과 같은 어림) |
| 2015 B 20 | $4$ | ④ $\frac43$ | |
| 2014 B 28 | $4$ | $16$ | |
| 2013 가 29 | $4$ | $16$ | |
| 2012 가 27 | $4$ | $65$ | |
| 2010 가 28 | $3$ | ④ $1$ | $\theta \to \frac{\pi}{4}$ — 작은 각은 $\theta - \frac{\pi}{4}$ |
| 2009 가 30 | $4$ | $17$ | $\theta \to \pi$ — 작은 각은 $\pi - \theta$ |

이 글에서 자세히 푼 여섯 문항을 함께 정리하면 다음과 같습니다.

| 문항 | 핵심 | 답 |
|---|---|---|
| 2017 가 14 | $S = \frac12(1-\cos\theta)^2 \approx \frac{\theta^4}{8}$ | ① $\frac18$ |
| 2008 가 28 | $S = \frac12\tan^2\frac{\theta}{2}\sin 2\theta \approx \frac{\theta^3}{4}$ | ② $\frac14$ |
| 2018 가 17 | 길이의 차수 $1 \to 2 \to 3$, $S \approx \frac{\theta^5}{16}$ | ③ $\frac{1}{16}$ |
| 2011 가 30 | $\ln(1+\sin\theta) \approx \theta$, $S \approx \frac{\theta^3}{2}$ | $30$ |
| 2019 가 18 | $\overline{\mathrm{CE}}$ 에서 상수가 지워지고 $\approx \theta$ | ② $\frac12$ |
| 2023 미적분 28 | $3f$, $2g$ 의 주요 항 $3\theta$ 가 지워지고 $2\theta^2$ | ② $2$ |

## 한 줄 정리

<aside>

$\theta \to 0$ 에서 $\sin\theta \approx \theta$, $\tan\theta \approx \theta$, $1 - \cos\theta \approx \frac{\theta^2}{2}$ 로 바꾸는 어림은 **곱하기·나누기에서는 극한값을 정확히 주지만**, 더하기·빼기에서 **주요 항끼리 지워지면** $0$ 이라는 틀린 답을 주므로, 그때는 $\sin\theta = \theta - \frac{\theta^3}{6} + \cdots$ 처럼 한 차수 더 전개하거나 정확한 식에서 먼저 정리해야 합니다.

</aside>
