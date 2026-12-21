"""Manual backprop example."""

# Forward
x = 2.0
w = 3.0
b = 1.0
target = 10.0

y = w * x + b  # linear
loss = (y - target) ** 2  # squared error

print("forward: y=", y, "loss=", loss)

# Backward
dL_dy = 2 * (y - target)
dy_dw = x
dy_db = 1.0
dy_dx = w

dL_dw = dL_dy * dy_dw
dL_db = dL_dy * dy_db
dL_dx = dL_dy * dy_dx

print("dL/dy:", dL_dy)
print("dL/dw:", dL_dw)
print("dL/db:", dL_db)
print("dL/dx:", dL_dx)

# One gradient descent update
lr = 0.1
w_new = w - lr * dL_dw
b_new = b - lr * dL_db
y_new = w_new * x + b_new
loss_new = (y_new - target) ** 2
print("updated w,b:", w_new, b_new)
print("new y:", y_new, "new loss:", loss_new)

# Two-layer composition example: z = sigmoid(w*x+b), L=(z-t)^2
import math


def sigmoid(v):
    return 1 / (1 + math.exp(-v))


x2, w2, b2, t2 = 1.0, 2.0, -1.0, 1.0
a2 = w2 * x2 + b2
z2 = sigmoid(a2)
L2 = (z2 - t2) ** 2

# backward
dL_dz = 2 * (z2 - t2)
dz_da = z2 * (1 - z2)  # sigmoid derivative
da_dw = x2
da_db = 1.0
dL_dw2 = dL_dz * dz_da * da_dw
dL_db2 = dL_dz * dz_da * da_db
print("\n2-layer example")
print("z:", z2, "loss:", L2)
print("dL/dw:", dL_dw2, "dL/db:", dL_db2)
