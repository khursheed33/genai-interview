# Module 2 Solutions — Math Foundations

Reference calculations and code.

## Lesson 1

### Easy
```python
import numpy as np
a = np.array([1,2,3]); b = np.array([4,5,6])
print(a @ b)           # 32
print(np.linalg.norm(a))  # 3.7416573867739413
```
Hand: `1*4+2*5+3*6=32`; norm `sqrt(1+4+9)=sqrt(14)`.

### Medium
Hand:
AB = [[1*2+2*4, 1*1+2*5],[0*2+3*4, 0*1+3*5]] = [[10,11],[12,15]]
A^T = [[1,0],[2,3]]
Verify with NumPy `@` and `.T`.

### Hard
`score = 0.1*30 + 0.001*50000 - 5 = 3 + 50 - 5 = 48`. Income contributes most in raw units. Raw scales distort comparisons; standardize features before learning weights (covered in Module 3).

## Lesson 2

### Easy
A = diag(2,5): v=[1,0] -> lambda=2; v=[0,1] -> lambda=5. Verify by multiplication.

### Medium
```python
import numpy as np
A = np.array([[2.,1.],[1.,3.]])
U,s,Vt = np.linalg.svd(A)
print(np.allclose(A, U@np.diag(s)@Vt))  # True
```

### Hard
```python
import numpy as np
u = np.array([1.,2.,3.]); v = np.array([4.,5.])
B = np.outer(u, v)
U,s,Vt = np.linalg.svd(B)
print(s)  # one large, others ~0
```

## Lesson 3

### Easy
`f'(x)=6x+2`; at `x=2`, `14`.
Numerical check: `(f(2+h)-f(2-h))/(2h) ≈ 14`.

### Medium
`L=(2w-6)^2 = e^2`, `e=2w-6`, `dL/dw=2e*2=4(2w-6)=8w-24`.
Start w=1:
- grad = 8-24 = -16; w = 1 - 0.1*(-16)=2.6
- grad = 20.8-24 = -3.2; w = 2.6 + 0.32 = 2.92
Converging to 3.

### Hard
```python
import numpy as np

def grad_numerical(f, x, h=1e-5):
    return (f(x+h)-f(x-h))/(2*h)

f = lambda x: x**3 - 2*x
print(grad_numerical(f, 1.5))  # 3*1.5^2 - 2 = 4.75
```

## Lesson 4

### Easy
`dy/da=3`, `da/dx=2` -> `dy/dx=6`.

### Medium
x=1, w=2, b=0: y=2, e=2-4=-2, L=4.
dL/dy=2*(-2)=-4; dy/dw=x=1; dy/db=1.
dL/dw=-4, dL/db=-4.

### Hard
z=sigmoid(y)=sigmoid(2)=0.8808, L=(z-4)^2.
dL/dz=2(z-4)=-6.2384; dz/dy=z(1-z)=0.1050.
dL/dy=dL/dz*dz/dy ≈ -0.655; dL/dw=dL/dy*x ≈ -0.655.

## Lesson 5

### Easy
`E = 0.3*10 + 0.7*0 = 3` dollars.

### Medium
p_spam=0.2, p_ham=0.8, p_flag|spam=0.9, p_flag|ham=0.1.
p_flag=0.9*0.2 + 0.1*0.8 = 0.18+0.08=0.26.
p_spam|flag=0.18/0.26≈0.692.

### Hard
```python
import numpy as np
for p in [0.3, 0.7]:
    s = np.random.default_rng(0).binomial(1, p, 10000)
    print(p, s.mean())  # close to p
```

## Lesson 6

### Easy
Data `[10,12,11,13,100]`:
mean = 146/5 = 29.2; median = 12; std inflated by 100.

### Medium
SE = 10/sqrt(64)=1.25; CI = 50 ± 1.96*1.25 = 50 ± 2.45 = [47.55, 52.45].

### Hard
Examples:
1. Ice cream sales vs drowning rate: both increase in summer; heat is common cause.
2. Number of fire trucks at a fire vs damage: bigger fires cause both; trucks don't cause damage.

## Lesson 7

### Easy
H([0.5,0.5]) = 1 bit; H([1,0]) = 0 bits (no uncertainty).

### Medium
CE(true=[1,0], pred=[0.9,0.1]) = -log2(0.9) ≈ 0.152 bits.
CE([1,0],[0.6,0.4]) = -log2(0.6) ≈ 0.737 bits.
Higher probability to true class -> lower CE.

### Hard
Using code from lesson:
- D_KL(P||Q) ≈ 0.737 bits
- D_KL(Q||P) ≈ 0.278 bits
They differ because KL is asymmetric (penalizes different mismatches differently).

## Lesson 8

### Easy
f(x)=(x-5)^2, grad=2(x-5), eta=0.1, x0=0:
x1=1, x2=1.8, x3=2.44, x4=2.952, x5=3.3616.

### Medium
eta=0.01: slow but stable convergence; eta=0.1: good; eta=1.1: diverges/oscillates.

### Hard
```python
import numpy as np

X = np.array([0.,1.,2.,3.,4.])
y = 2*X + 1
w,b = 0.,0.
lr = 0.01
for _ in range(300):
    yhat = w*X+b
    e = yhat-y
    dw = (2/len(X))*np.sum(e*X)
    db = (2/len(X))*np.sum(e)
    w -= lr*dw; b -= lr*db
print(w,b)  # near 2,1
```

## Checkpoint (reference outline)

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)

# Linear regression
X = np.linspace(0,5,50)
y = 3*X + 2 + rng.normal(0,0.5,size=len(X))
w,b = 0.,0.
lr = 0.01
losses_lin = []
for _ in range(300):
    e = w*X+b-y
    losses_lin.append(np.mean(e**2))
    w -= lr*(2/len(X))*np.sum(e*X)
    b -= lr*(2/len(X))*np.sum(e)

# Logistic regression
X2 = rng.normal(size=200)
y2 = (X2 + rng.normal(0,0.5,size=200) > 0).astype(float)
w2,b2 = 0.,0.
lr2 = 0.1
losses_log = []
for _ in range(500):
    z = w2*X2+b2
    p = 1/(1+np.exp(-z))
    eps = 1e-12
    p = np.clip(p, eps, 1-eps)
    loss = -np.mean(y2*np.log(p)+(1-y2)*np.log(1-p))
    losses_log.append(loss)
    dz = p-y2
    w2 -= lr2*np.mean(dz*X2)
    b2 -= lr2*np.mean(dz)

fig, ax = plt.subplots(1,2,figsize=(10,4))
ax[0].plot(losses_lin); ax[0].set_title("Linear loss")
ax[1].plot(losses_log); ax[1].set_title("Logistic loss")
for a in ax:
    a.set_xlabel("step"); a.set_ylabel("loss")
plt.tight_layout()
plt.savefig("module2_checkpoint_losses.png", dpi=150)
print("linear w,b:", w,b, "logistic w,b:", w2,b2)
```

Explanation should connect: gradients point uphill, we step downhill; too-large learning rate diverges; loss should decrease smoothly.
