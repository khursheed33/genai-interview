# Module 4 Solutions — Deep Learning Fundamentals

Reference answers and code sketches.

## Lesson 1

### Easy
`0.5*1 + (-0.25)*2 + 0.1 = 0.5 - 0.5 + 0.1 = 0.1`.

### Medium
Use the same `W1,b1,W2,b2` structure with a new `x`; compute `h=relu(W1@x+b1)`, `y=W2@h+b2`.

### Hard
Matrix multiplication is associative. Without activations, an L-layer linear network is equivalent to a single linear map, so depth adds no expressive power. ReLU inserts nonlinearity.

## Lesson 2

### Easy
- ReLU: `[0,0,0,1,2]`
- sigmoid: `[0.119,0.269,0.5,0.731,0.881]`
- tanh: `[-0.964,-0.762,0,0.762,0.964]`

### Medium
Subtract max 3: `[exp(-2),exp(-1),exp(0)] / sum` → `[0.090,0.245,0.665]`. CE = `-log(0.665) ≈ 0.408`.

### Hard
MSE = `(1-0.01)^2 = 0.9801`. CE = `-log(0.01) ≈ 4.605`. CE grows without bound as confidence approaches zero on the true class.

## Lesson 3

### Easy
With `W2=1`, `yhat=3`, `delta2=-2`, `dW2=-4`, `db2=-2`, `dW1=-8`, `db1=-4` (using the same setup as the lesson).

### Medium
`p=sigmoid(z)`, BCE `L=-(y log p + (1-y)log(1-p))`, `dp/dz=p(1-p)`. Chain rule gives `dL/dz=p-y`.

### Hard
For each layer `l`: `delta_L=(yhat-y)` (MSE with factor 1/2), `delta_l=(W_{l+1}^T delta_{l+1}) * relu'(z_l)`. Then `dW_l=delta_l a_{l-1}^T`, `db_l=delta_l`.

## Lesson 4

### Easy
Typical output: epoch 0 loss around 1–3; final loss near 0.

### Medium
A wider hidden layer usually reaches equal or lower final loss, with diminishing returns.

### Hard
Use `(loss(x+h)-loss(x-h))/(2h)` per parameter and compare to analytic gradients; differences should be small (~1e-7 to 1e-4 depending on scale).

## Lesson 5

### Easy
All converge; Adam/momentum usually reach lower loss faster than plain SGD at the same learning rate.

### Medium
0.01 slow, 0.1 stable, 0.5 may oscillate or overshoot.

### Hard
Maintain `m`, `v`, apply bias correction, and use identical update formula; compare trajectories to the notebook.

## Lesson 6

### Easy
`sqrt(2/512) ≈ 0.0625`.

### Medium
`0.5^20 ≈ 9.54e-7`, so the signal nearly vanishes.

### Hard
Inverted dropout scales kept activations by `1/(1-p)`, so expected value is approximately the original.

## Lesson 7

### Easy
`y=8`, `dy/dx=3x^2=12`.

### Medium
Adam often reduces loss faster than SGD; exact values depend on initialization.

### Hard
Use `TensorDataset(X,y)`, `DataLoader(..., batch_size=8, shuffle=True)`, and the same train loop.

## Lesson 8

### Easy
Output stays `32x32` with `kernel_size=3`, `padding=1`, stride 1.

### Medium
After two pools, spatial size is `7x7` from `28x28`; another block gives `3x3`. Final linear input must be `channels*3*3`.

### Hard
Common confusions: T-shirt/shirt, pullover/coat, sneaker/ankle boot. Look for ambiguous silhouettes.

## Lesson 9

### Easy
Final loss is typically small after 300 steps; see notebook output.

### Medium
LSTM often fits slightly better/slower because of extra parameters; compare final losses.

### Hard
Gradients must travel many steps; repeated multiplication by small factors makes early influence vanish, and hidden state is overwritten by later inputs.

## Lesson 10

### Easy
Final loss should be near zero (typically <0.01).

### Medium
Loss oscillates, explodes, or becomes `NaN`; learning rate is too large.

### Hard
Track best validation loss, increment patience when no improvement, stop after patience threshold, and save `model.state_dict()` at the best point.

## Checkpoint (outline)

- Use `random_seed=42`, record device (`mps` or `cpu`), torch/torchvision versions.
- Split 6000 train images into ~5000 train / 1000 val; keep 1000 test.
- Plot train/val loss each epoch.
- Report test accuracy and confusion matrix.
- Write 3–5 bullets on errors and limitations.
